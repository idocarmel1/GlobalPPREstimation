"""Run an explicitly authorized project-wide SPPR policy migration."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime
from functools import partial
from pathlib import Path
import json
import re
import tempfile
from time import monotonic, sleep
from zoneinfo import ZoneInfo

from tools.project_core.calculations.coverage import _complete_model, _context, _metadata, _settings_book
from tools.project_core.calculations.ee_floor_execution import load_execution, save_execution
from tools.project_core.calculations.ee_floor_migration import prepare, recorded_runtime_replay, target_flags
from tools.project_core.calculations.seabird_groups import documented_seabird_groups
from tools.project_core.registry.discovery import discover_models, discover_regions, project_root, region_directory
from tools.project_core.registry.writes import central_lock
from tools.project_core.workbooks.workbooks import overview, read_book, records, sha
from tools.scientific_helpers.sppr.configuration import resolve_audited_configuration
from tools.scientific_helpers.sppr.method_coverage import ENGINE, compute_methods, method_inventory, method_settings_inventory

WARM_POOL_MODEL = '941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)'
WARM_POOL_UNITS = ('EEZ_096', 'EEZ_090', 'EEZ_157', 'EEZ_316', 'EEZ_361', 'EEZ_461',
                   'EEZ_463', 'EEZ_520', 'EEZ_583', 'EEZ_584', 'EEZ_585', 'EEZ_598',
                   'EEZ_608', 'EEZ_626', 'EEZ_704', 'EEZ_798', 'EEZ_941', 'HS_071')
HANDOFF_SELECTIONS = {**dict.fromkeys(WARM_POOL_UNITS, WARM_POOL_MODEL),
                      'LME_022': 'ICES_WGSAM2015_North_Sea_1991'}


def _say(message):
    print(message, flush=True)


def inventory(root, *, units=None, skip=()):
    """Include all canonical model paths. Retained books determine publication inputs."""
    registrations = {(row['unit_id'], row['model_id']): row for row in _metadata(root)}
    applications = defaultdict(list)
    for unit, workbook in discover_regions(root).items():
        if (units is not None and unit not in units) or unit in skip:
            continue
        models = discover_models(workbook.parent)
        if not models:
            continue
        settings = overview(_settings_book(workbook))
        for model_id, model in models.items():
            selected = settings.get('selected_model_id') == model_id
            current = selected and settings.get('results_model_id') == model_id
            snapshot = model.parent / 'results/regional_snapshot.xlsx'
            metadata = registrations.get((unit, model_id), {'unit_id': unit, 'model_id': model_id})
            applications[unit].append((model, workbook if current else snapshot,
                                       selected, metadata, (unit, model_id) in registrations))
    return applications


def _changes(path):
    seabirds, mixed_pools = documented_seabird_groups(path)
    return {'use_ee_floor': True, 'ee_floor': .10, 'runtime_policy': {
        'use_ge_floor': True, 'ge_floor': .03,
        'seabirds': sorted([seq, name] for seq, name in seabirds.items()),
    }}, mixed_pools


def _compute_application(root, model, flags, methods, evidence, progress, *, join_staging=False,
                         cache_only=False):
    """Share this run's food-web solve only across byte-identical Warm Pool applications."""
    work = model.parent / 'model_validation/work'
    if join_staging and any(work.glob('.sppr-stage-*')):
        progress(f'{model.parent.name}: waiting for the in-flight local execution checkpoint')
        # This only bounds the wait for a potentially orphaned staging folder.
        # The solver's audited time limits and method settings remain separate.
        deadline = monotonic() + 3900
        while any(work.glob('.sppr-stage-*')) and monotonic() < deadline:
            sleep(15)
        context = _context(root, model, flags)
        settings = method_settings_inventory(methods, flags, model)
        checked = load_execution(model.parent, context, methods, settings, evidence)
        if checked:
            return checked['calculated']
    if model.parent.name == WARM_POOL_MODEL:
        context = _context(root, model, flags)
        settings = method_settings_inventory(methods, flags, model)
        for unit in WARM_POOL_UNITS:
            peer = discover_models(region_directory(root, unit)).get(WARM_POOL_MODEL)
            if peer is None or peer == model or sha(peer) != context['model_sha256']:
                continue
            cached = load_execution(peer.parent, context, methods, settings, evidence)
            if cached:
                result = cached['calculated']
                if any(outcome['status'] != 'ok' and
                       (outcome.get('exception') or {}).get('type') != 'NotImplementedError'
                       for outcome in result['methods'].values()):
                    continue
                for outcome in result['methods'].values():
                    outcome.setdefault('shared_warm_pool_execution', {'unit_id': unit,
                        'model': peer.relative_to(root).as_posix(), 'checkpoint': cached['reference']})
                progress(f'{model.parent.name}: authenticated {len(methods)} same-run method outcomes from {unit}')
                return result
    if cache_only:
        raise ValueError('No authenticated staged method package for this exact application')
    return compute_methods(model, flags, methods, evidence, progress=progress)


def _stage_unit(root, jobs, methods):
    """Checkpoint independent calculations while regional writers finish their work."""
    for model, workbook, _, metadata, _ in jobs:
        if not workbook.is_file():
            continue
        label = f"{metadata['unit_id']}/{model.parent.name}"
        _say(f'{label}: preparing audited runtime')
        try:
            workbook_hash = sha(workbook)
            book = read_book(workbook)
            manifest_path = model.parent / 'results/result_manifest.json'
            manifest = json.loads(manifest_path.read_bytes()) if manifest_path.is_file() else {}
            flags = resolve_audited_configuration(model.parent, book, manifest)
            request, _ = _changes(model)
            migration = prepare(model, flags, methods, request)
            if migration is None:
                _say(f'{label}: policy package already adopted')
                continue
            target = migration['flags']
            context = _context(root, model, target)
            settings = method_settings_inventory(methods, target, model)
            work = model.parent / 'model_validation/work'
            work.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(dir=work, prefix='.sppr-stage-') as temporary:
                stage = Path(temporary)
                cached = load_execution(model.parent, context, methods, settings, stage)
                if not cached:
                    result = _compute_application(root, model, target, methods, stage, _say)
                    if sha(workbook) != workbook_hash or _context(root, model, target) != context:
                        raise ValueError('A calculation input changed during staging')
                    save_execution(model.parent, context, methods, settings, result, stage)
            _say(f'{label}: {len(methods)} method outcomes checkpointed')
        except Exception as error:
            _say(f'{label}: staging blocked — {error}')


def _summary(outcomes):
    compact = {}
    for key, result in outcomes.items():
        exception = result.get('exception') or {}
        detail = exception.get('message') if isinstance(exception, dict) else str(exception)
        reason = '; '.join(dict.fromkeys(part for part in (result.get('reason'), detail) if part))
        diagnostic = result.get('diagnostics') or {}
        shared = result.get('shared_warm_pool_execution')
        if shared:
            reason = '; '.join(part for part in (reason, f"Identical same-run food-web solve from {shared['unit_id']}") if part)
        compact[key] = {'status': result.get('status', 'recorded'), 'reason': reason,
                        'diagnostic': diagnostic.get('status'), 'evidence': result.get('evidence')}
    return compact


def _publication_status(workbook, model_id):
    book = read_book(workbook, sheets=['PPR'])
    status = defaultdict(set)
    for row in records(book, 'PPR', 'Annual'):
        if row.get('model_id') == model_id and row.get('metric') == 'ppr':
            status[row['method']].add(str(row['status']))
    return {key: sorted(values) for key, values in status.items()}


def _staged_outcomes(root, model, workbook, methods, request):
    work = model.parent / 'model_validation/work'
    if not any(work.glob('*_ee_floor_execution*/outputs/receipt.json')):
        return None
    manifest = model.parent / 'results/result_manifest.json'
    saved = json.loads(manifest.read_bytes()) if manifest.is_file() else {}
    flags = resolve_audited_configuration(model.parent, read_book(workbook), saved)
    flags = recorded_runtime_replay(model, flags)
    flags = target_flags(flags, request['use_ee_floor'], request['ee_floor'],
                         sha(ENGINE / 'PPRCalculator.py'), runtime_policy=request['runtime_policy'])
    context = _context(root, model, flags)
    settings = method_settings_inventory(methods, flags, model)
    with tempfile.TemporaryDirectory(dir=work, prefix='.sppr-outcome-check-') as scratch:
        return load_execution(model.parent, context, methods, settings, Path(scratch))


def _run_unit(root, jobs, methods, *, staged_only=False):
    reports = []
    for model, workbook, selected, metadata, registered in jobs:
        model_id, unit = metadata['model_id'], metadata['unit_id']
        report = {'unit': unit, 'model': model_id, 'selected': selected,
                  'registered': registered, 'model_path': model.relative_to(root).as_posix()}
        _say(f'{unit}/{model_id}: checking runtime and regional inputs')
        request = None
        try:
            request, mixed = _changes(model)
            report.update(seabirds=request['runtime_policy']['seabirds'], mixed=mixed)
            if workbook.is_file():
                compute = partial(_compute_application, root, join_staging=not staged_only,
                                  cache_only=staged_only)
                _, output = _complete_model(root, metadata, methods, progress=_say,
                                            compute=compute, ee_floor=request,
                                            scoped_registration=staged_only)
                report.update(status='integrated', reused=output['reused'],
                              methods=_summary(output['methods']), publication=_publication_status(workbook, model_id))
            else:
                if staged_only:
                    continue
                manifest_path = model.parent / 'results/result_manifest.json'
                manifest = json.loads(manifest_path.read_bytes()) if manifest_path.is_file() else {}
                flags = resolve_audited_configuration(model.parent, {}, manifest)
                flags = recorded_runtime_replay(model, flags)
                flags = target_flags(flags, True, .10, sha(ENGINE / 'PPRCalculator.py'),
                                     runtime_policy=request['runtime_policy'])
                diagnostics = model.parent / 'results/diagnostics'
                diagnostics.mkdir(parents=True, exist_ok=True)
                with tempfile.TemporaryDirectory(dir=diagnostics, prefix='.sppr-run-') as stage:
                    stage = Path(stage)
                    result = compute_methods(model, flags, methods, stage, progress=_say)
                    for source in stage.iterdir():
                        destination = diagnostics / 'sppr_run_20261119' / source.name
                        destination.parent.mkdir(exist_ok=True)
                        if not destination.exists():
                            source.rename(destination)
                        elif sha(destination) != sha(source):
                            raise ValueError(f'Existing diagnostic evidence differs: {destination.name}')
                report.update(status='diagnostics only', methods=_summary(result['methods']),
                              reason='No compatible regional calculation workbook or catch allocation is available')
        except Exception as error:
            reason = f'{type(error).__name__}: {error}'.strip()
            if not workbook.is_file():
                reason = 'No compatible regional calculation workbook. ' + reason
            staged = None
            if request and workbook.is_file():
                try:
                    staged = _staged_outcomes(root, model, workbook, methods, request)
                except (ValueError, OSError) as verification_error:
                    reason += f' Staged evidence could not be authenticated. {verification_error}'
            if staged:
                report.update(status='staged only', reason=reason, checkpoint=staged['reference']['path'],
                              methods=_summary(staged['calculated']['methods']))
            else:
                report.update(status='blocked', reason=reason,
                              methods={key: {'status': 'not_run', 'reason': reason} for key in methods})
            _say(f'{unit}/{model_id}: {reason}')
        reports.append(report)
    return reports


def _entry(value):
    return str(value).replace('|', '\\|').replace('\r', '').replace('\n', ' ')


def _reopened_mammals(root):
    policy = root / 'tools/project_core/maps/researcher_group_scope.js'
    names = re.search(r'const mammalGroups=new Set\(\[(.*?)\]\)', policy.read_text(encoding='utf-8'), re.S)
    labels = set(re.findall(r"'([^']+)'", names.group(1)))
    reopened = []
    for row in _metadata(root):
        review = row.get('researcher_review_summary')
        excluded = json.loads(review).get('excluded_group_ids', []) if review else []
        affected = [name for name in excluded if name.strip().lower() in labels]
        if affected:
            reopened.append(f"- `{row['unit_id']}` / `{row['model_id']}` — {', '.join(affected)}")
    return sorted(reopened)


def _verify_handoff(applications):
    for unit, model_id in HANDOFF_SELECTIONS.items():
        if not any(model.parent.name == model_id and selected and registered
                   for model, _, selected, _, registered in applications.get(unit, [])):
            raise ValueError(f'Regional handoff has not registered {unit}/{model_id} as selected')


def _publish(root, reports):
    from tools.project_core.maps.build_html import _build
    from tools.project_core.maps.original_atlas_data import branch, embedded, fill_annual
    from tools.project_core.registry.publication import publication_transaction
    from tools.project_core.registry.update_project import _update

    integrated = {(report['unit'], report['model']) for report in reports if report['status'] == 'integrated'}
    incomplete_handoffs = sorted(set(HANDOFF_SELECTIONS.items()) - integrated)
    if incomplete_handoffs:
        names = ', '.join(f'{unit}/{model}' for unit, model in incomplete_handoffs)
        raise ValueError(f'Current result packages must be adopted before publishing the regional handoffs: {names}')

    regions = discover_regions(root)
    units = set(HANDOFF_SELECTIONS) | {report['unit'] for report in reports if report['status'] == 'integrated'}
    workbooks = [regions[unit] for unit in sorted(units)]
    workbook = root / 'Project.xlsx'
    review_before = _review_identity(root)
    atlas = root / 'interactive_map'
    values = []
    with publication_transaction(root, workbooks, units=set()) as publication:
        _say(f'Reconciling {len(workbooks)} regional workbooks in Project.xlsx')
        _update(root, workbooks)
        publication.checkpoint([workbook])
        _say('Regenerating the canonical map, trends and sources pages')
        _build(workbook, only_units=units)
        if _review_identity(root) != review_before:
            raise ValueError('Signed review records changed during publication')
        fingerprint = sha(workbook)
        map_data, _ = embedded(atlas / 'index.html', 'DB')
        trends, _ = embedded(atlas / 'trends.html', 'SERIES_DB')
        project = read_book(workbook, sheets=['Regions & status'])
        registered = {row['unit_id'] for row in records(project, 'Regions & status', 'Regions')}
        if (set(trends['units']) != registered or set(map_data['network']['simple_units']) != registered
                or {row['unit_id'] for row in map_data['regions']} != registered):
            raise ValueError('Published region inventory differs from Project.xlsx')
        for page in ('index.html', 'trends.html'):
            content = (atlas / page).read_text(encoding='utf-8')
            if f'<meta name="ppr-project-sha256" content="{fingerprint}">' not in content:
                raise ValueError(f'{page} publication fingerprint differs from Project.xlsx')
        for unit, expected in HANDOFF_SELECTIONS.items():
            mapped, trended = map_data['network']['units'][unit], trends['units'][unit]
            map_selected = mapped['models'][mapped['default_model']]
            if map_selected['id'] != expected or trended['default_model'] != expected:
                raise ValueError(f'{unit}: map and trends must both select {expected}')
            trend_selected = next(item for item in trended['models'] if item['id'] == expected)
            digest = sha(regions[unit])
            if map_selected.get('workbook_sha256') != digest or trend_selected.get('workbook_sha256') != digest:
                raise ValueError(f'{unit}: published selected model workbook differs from the current regional workbook')
            if map_selected.get('scopes') != trend_selected.get('taxon_scopes'):
                raise ValueError(f'{unit}: map and trends model coefficients disagree')
            book = read_book(regions[unit], sheets=['PPR'])
            rows = [row for row in records(book, 'PPR', 'Annual')
                    if row['model_id'] == expected and row['scope'] == 'all' and row['method'] == 'new_GE']
            actual = trend_selected.get('scopes', {}).get('all', {}).get('methods', {}).get('new_GE')
            if rows:
                if actual is None:
                    raise ValueError(f'{unit}: saved GE annual results are absent in trends')
                expected_record = fill_annual(rows)
                saved_branch, trend_branch = [branch(item, 'method', 'catch') for item in (expected_record, actual)]
                for field in ('ppr', 'catch', 'covered_catch'):
                    saved = _excel_numbers(saved_branch.get(field))
                    published = _excel_numbers(trend_branch.get(field))
                    if saved != published:
                        raise ValueError(f'{unit}: workbook and trends aggregate disagree for {field}')
                if saved_branch.get('status') != trend_branch.get('status'):
                    raise ValueError(f'{unit}: workbook and trends aggregate disagree for status')
                year = trends['years'].index(2019)
                amounts = [(saved_branch.get(field) or [None] * len(trends['years']))[year]
                           for field in ('ppr', 'catch', 'covered_catch')]
                values.append(f"- `{unit}` — 2019 raw regional GE PPR {amounts[0]}, catch {amounts[1]}, covered catch {amounts[2]} t. Status `{saved_branch.get('status')}`.")
            else:
                if actual is not None:
                    raise ValueError(f'{unit}: trends has GE annual totals absent in the current regional workbook')
                values.append(f'- `{unit}` — current workbook has no GE annual totals for the selected model.')
    return [f'- [Project.xlsx](../Project.xlsx), SHA-256 `{fingerprint}`.',
            '- [Map](../interactive_map/index.html), [trends](../interactive_map/trends.html), '
            'and [sources](../interactive_map/sources.html).', '',
            'The map and trends point to the current workbook and the designated selected model '
            'for all 18 Warm Pool applications and the North Sea.', '',
            'Raw all-source GE workbook and trend reconciliation before browser group filtering.', '', *values]


def _review_identity(root):
    from tools.project_core.validation.researcher_review import FIELDS
    return {(row['unit_id'], row['model_id']): tuple(row.get(key) for key in FIELDS) for row in _metadata(root)}


def _excel_numbers(values):
    if values is None:
        return None
    # Match the workbook's existing numeric digest across the two saves.
    return [format(value, '.16g') if isinstance(value, (float, int)) else value for value in values]


def _write_settings(root, reports, methods, *, total, mammals, publication=None):
    path = root / 'regions/SPPR_RUN_SETTINGS_2026-11-19.md'
    status = Counter(report['status'] for report in reports)
    method_status = Counter(outcome['status'] for report in reports for outcome in report['methods'].values())
    rows = [
        '# Project-wide SPPR run, 19 November 2026', '',
        f'Last recorded at {datetime.now(ZoneInfo("Asia/Jerusalem")).isoformat()} (Israel time).', '',
        f'Calculator SHA-256 `{sha(ENGINE / "PPRCalculator.py")}`. Model-local execution evidence '
        'records the realized constructor, solver options, Monte Carlo draws and archived engine identities.', '',
        'The run replays each audited initialization, then applies GE 0.03 before testing '
        'for EE below 0.10. Eligible groups receive EE 0.10 on the post-GE state. '
        'The engine preserves the separate TE zero-EE method option.', '',
        'Warm Pool applications may share a food-web solve from this run when canonical model bytes, '
        'audited flags, engine identity, and method settings independently match. Each application '
        'uses its own catch and mapping for regional results.', '',
        'Seabird M0 is removed from all detritus routing after the floors. The exported '
        'mortality is accounted for once, and egestion keeps its audited pool routing. '
        'Each group is keyed to its source sequence and exact name. Mixed groups without '
        'a separately identifiable seabird component are listed as exceptions.', '',
        'Catch and PPR use the existing weights and include mammals. Map and trends '
        'include previously excluded mammals by default. The signed exclusions remain '
        'historical evidence and keep their original wording.', '',
        '## Mammal groups restored to the default selections', '',
        *mammals, '',
        '## Coverage', '',
        f'{len(reports)} of {total} applications recorded. Outcomes by application are {dict(status)}.', '',
        f'{sum(method_status.values())} method outcomes recorded. Outcomes by status are {dict(method_status)}.', '',
        'Canonical methods in exporter order', '',
        *[f'{index}. `{name}`' for index, name in enumerate(methods, 1)], '',
        '## Application outcomes', '',
    ]
    for report in sorted(reports, key=lambda row: (row['unit'], row['model'])):
        model_dir = Path(report['model_path']).parent.relative_to('regions').as_posix()
        selection = 'selected' if report['selected'] else 'candidate'
        rows += [f"### {report['unit']} / {report['model']}", '',
                 f"{selection.capitalize()}, {report['status']}. [Canonical model](<{model_dir}/model.json>)."]
        if report.get('seabirds'):
            rows.append('Seabird IDs and names ' + ', '.join(f'{i} `{name}`' for i, name in report['seabirds']) + '.')
        if report.get('mixed'):
            rows.append('Unresolved mixed groups ' + ', '.join(f'{i} `{name}`' for i, name in report['mixed'].items()) + '.')
        if report.get('reason'):
            rows.append(_entry(report['reason']))
        if report['status'] == 'integrated':
            rows.append(f'[Result manifest](<{model_dir}/results/result_manifest.json>).')
        elif report['status'] == 'diagnostics only':
            rows.append(f'[Execution evidence](<{model_dir}/results/diagnostics/sppr_run_20261119>).')
        elif report['status'] == 'staged only':
            rows.append(f"[Execution checkpoint](<{model_dir}/{report['checkpoint']}>).")
        groups = defaultdict(list)
        for method, result in report['methods'].items():
            groups[(result['status'], result.get('diagnostic'), result.get('reason'))].append(method)
        rows.append('')
        for (state, diagnostic, reason), keys in groups.items():
            note = ' · '.join(_entry(value) for value in (state, diagnostic, reason) if value)
            rows.append(f"- {', '.join(f'`{key}`' for key in keys)} — {note}")
        recorded = report.get('publication', {})
        if report['status'] == 'integrated':
            rows += ['', 'Regional PPR statuses excluding universally available scopes', '']
            for key in methods:
                values = recorded.get(key, ['unavailable: no saved regional PPR row'])
                if values != ['ok']:
                    rows.append(f"- `{key}` — {' · '.join(map(_entry, values))}")
        rows.append('')
    rows += ['## Shared outputs', '', *(publication or ['Final publication is pending.']), '']
    pending = path.with_suffix('.md.writing')
    pending.write_text('\n'.join(rows), encoding='utf-8')
    pending.replace(path)


def run(root, *, workers, plan=False, stage_only=False, skip=(), stage_units=None, adopt_units=None):
    root = Path(root).resolve()
    methods = method_inventory()
    if plan:
        applications = inventory(root)
        for pairs in applications.values():
            for model, workbook, selected, metadata, registered in pairs:
                _say((metadata['unit_id'], model.parent.name, selected, workbook.is_file(), registered))
        _say(f'{sum(map(len, applications.values()))} applications × {len(methods)} methods')
        return
    if stage_only:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            jobs = [pool.submit(_stage_unit, root, pairs, methods)
                    for pairs in inventory(root, units=stage_units, skip=skip).values()]
            for job in as_completed(jobs):
                job.result()
        return
    if adopt_units:
        applications = inventory(root, units=adopt_units)
        with ProcessPoolExecutor(max_workers=workers) as pool:
            futures = [pool.submit(_run_unit, root, jobs, methods, staged_only=True)
                       for jobs in applications.values()]
            for future in as_completed(futures):
                for report in future.result():
                    _say(f"{report['unit']}/{report['model']}: {report['status']}")
        return
    with central_lock(root):
        applications = inventory(root)
        _verify_handoff(applications)
        total = sum(map(len, applications.values()))
        reports = []
        mammals = _reopened_mammals(root)
        _write_settings(root, reports, methods, total=total, mammals=mammals)
        with ProcessPoolExecutor(max_workers=workers) as pool:
            futures = {pool.submit(_run_unit, root, pairs, methods): unit
                       for unit, pairs in applications.items()}
            for future in as_completed(futures):
                reports.extend(future.result())
                _write_settings(root, reports, methods, total=total, mammals=mammals)
                _say(f'{futures[future]} finished. {len(reports)}/{total} applications accounted for.')
        if len(reports) != total or any(set(row['methods']) != set(methods) for row in reports):
            raise ValueError('Incomplete canonical SPPR coverage ledger')
        try:
            publication = _publish(root, reports)
        except Exception as error:
            _write_settings(root, reports, methods, total=total, mammals=mammals,
                            publication=[f'Publication blocked. {_entry(error)}'])
            raise
        _write_settings(root, reports, methods, total=total, mammals=mammals, publication=publication)
        return reports


if __name__ == '__main__':
    arguments = argparse.ArgumentParser(description=__doc__)
    arguments.add_argument('--plan', action='store_true', help='List canonical applications without writes')
    arguments.add_argument('--stage-only', action='store_true', help='Checkpoint methods without adopting or publishing')
    arguments.add_argument('--skip-stage-units', nargs='*', default=[])
    arguments.add_argument('--stage-units', nargs='+')
    arguments.add_argument('--adopt-staged-units', nargs='+',
                           help='Adopt exact saved runs in disjoint units without shared writes')
    arguments.add_argument('--workers', type=int, default=3)
    options = arguments.parse_args()
    run(project_root(Path(__file__)), workers=options.workers, plan=options.plan,
        stage_only=options.stage_only, skip=options.skip_stage_units, stage_units=options.stage_units,
        adopt_units=options.adopt_staged_units)
