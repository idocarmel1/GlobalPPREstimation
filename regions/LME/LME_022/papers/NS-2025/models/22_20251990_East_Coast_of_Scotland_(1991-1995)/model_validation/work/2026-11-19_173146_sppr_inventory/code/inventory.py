"""Stage an SPPR inventory for the signed, completed Scotland runtime."""
from pathlib import Path
import argparse
import gzip
import hashlib
import json
import math
import shutil
import sys

RUN = Path(__file__).resolve().parents[1]
MODEL = RUN.parents[2]
ROOT = next(parent for parent in MODEL.parents if (parent/'Project.xlsx').is_file())
sys.path.insert(0, str(ROOT))

from tools.project_core.workbooks.workbooks import overview, read_book, records, sha
from tools.scientific_helpers.sppr import audited_runtime, method_coverage as adapter

RETAINED = {'new_GE': 'GE', 'new_TE_EEfix': 'TE', 'new_WithEgestion': 'With Egestion'}
CATEGORIES = {'fixed10': lambda key: key == 'SPPR_1995_TE0.1',
              'core': lambda key: key != 'SPPR_1995_TE0.1' and not (key.startswith('EwE_') or key.startswith('sym_')),
              'paths': lambda key: key.startswith('EwE_'),
              'symbolic': lambda key: key.startswith('sym_')}
PRIMARY = MODEL/'results/diagnostics/2026-11-14_171200_seabird_derived_ba'
REGIONAL = MODEL.parents[3]/'LME_022.xlsx'

def read(path):
    return json.loads(path.read_bytes())

def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, allow_nan=False, indent=2)+'\n', encoding='utf-8')

def ref(path, base=MODEL):
    return {'relative_path': path.relative_to(base).as_posix(), 'sha256': sha(path)}

def protected(path_hashes):
    for relative, digest in path_hashes.items():
        path = (ROOT/relative).resolve()
        if not path.is_relative_to(ROOT) or sha(path) != digest:
            raise ValueError(f'Pinned input changed: {relative}')

def prepare():
    manifest = MODEL/'results/result_manifest.json'
    pin = read(manifest)
    flags = pin['effective_flags']
    variant = read(PRIMARY/'run_manifest.json')
    canonical = MODEL/'model.json'
    runtime = MODEL/flags['runtime_initialization']['runtime']['relative_path']
    report = MODEL/'model_validation/validation.docx'
    source = MODEL/'sppr_source.xlsx'
    snapshot = MODEL/'results/regional_snapshot.xlsx'
    assert sha(runtime) == variant['runtime_corrected_sha256'] == flags['runtime_initialization']['runtime']['sha256']
    assert sha(canonical) == pin['canonical_model_sha256'] == variant['canonical_model_sha256']
    assert sha(REGIONAL) == sha(snapshot) == pin['snapshot_sha256']
    assert sha(source) == pin['coefficient_source_sha256']
    assert not flags['constructor']['use_ee_floor'] and not variant['use_ee_floor']
    assert flags['diagnostics'] == variant['method_options']
    assert flags['runtime_initialization']['configuration_id'] == variant['variant_id']
    pinned_paths = {manifest, canonical, snapshot, REGIONAL, source, report, runtime,
                    PRIMARY/'run_manifest.json', PRIMARY/'evidence_index.json',
                    Path(adapter.__file__), Path(audited_runtime.__file__),
                    adapter.ENGINE/'create_PPRS_excel.py'}
    for key, relative in flags['engine_sources'].items():
        path = MODEL/relative
        assert sha(path) == pin['code_identity'][key] == flags['engine_source_hashes'][key]
        pinned_paths.add(path)
    for item in flags['configuration_evidence']:
        path = MODEL/item['relative_path']
        assert sha(path) == item['sha256']
        pinned_paths.add(path)
    pins = {path.relative_to(ROOT).as_posix():sha(path) for path in sorted(pinned_paths)}
    replay = RUN/'inputs/completed_runtime_replay.json.gz'
    raw = read(runtime)
    # The legacy file is an attribute map. Wrap it in the adapter's inert mapping
    # envelope so the adapter can omit nested noncomputational historical objects.
    payload = {'type':'dict','items':list(raw.items())}
    replay.write_bytes(gzip.compress(json.dumps(payload,allow_nan=False,separators=(',',':')).encode(),mtime=0))
    flags['constructor']['use_ge_floor'] = False
    flags['audited_replay'] = {'schema_version':1,'mode':'completed_runtime','model_sha256':sha(canonical),
                               'runtime':ref(replay),'provenance':ref(PRIMARY/'run_manifest.json')}
    flags['mc'] = {'n_samples':100, 'TE_error_percent':10, 'TE_error_cut_percent':20, 'seed':20261119}
    flags['method_timeout_overrides_seconds'] = {'EwE_TE_EE':420, 'EwE_TE_noEE':240, 'MC_new_GE':260,
                                                  'MC_new_TE_EEfix':260}
    engine = adapter.engine_identity(flags,canonical)
    calc, _, _ = adapter._load(canonical, adapter._constructor(flags,canonical), flags)
    assert calc._DC.loc[22,22] == 0 and len(calc._groups_df) == 26
    assert math.isclose(calc.growth.loc[22],0.00012000000000000031, abs_tol=1e-15)
    book = read_book(REGIONAL,sheets=['Overview','Selected model groups','PPR','Diagnostics'])
    assert overview(book)['results_model_id'] == MODEL.name
    coeff = {(r['method'],r['scope'],r['group']):r['sppr']
             for r in records(book,'Selected model groups','Group SPPR')}
    previous_status = {(r['method'],r['scope']):r['status'] for r in records(book,'PPR','Annual')
                       if (r['metric'],r['catch_basis'],r['unidentified']) == ('ppr','catch','method')}
    existing = {}
    artifacts = {x['path']:x['sha256'] for x in read(PRIMARY/'evidence_index.json')['artifacts']
                 if x.get('availability')=='present'}
    for key, option in RETAINED.items():
        stem = 'corrected_' + option.replace(' ','_')
        result = PRIMARY/'outputs'/(stem+'.json')
        scopes = PRIMARY/'outputs'/(stem+'_scopes.json')
        for path in (result, scopes):
            assert sha(path) == artifacts[path.relative_to(PRIMARY).as_posix()], path
            pins[path.relative_to(ROOT).as_posix()] = sha(path)
        direct = read(result)
        settings = adapter.method_settings(key,flags,canonical)
        assert settings['kwargs']['TE_option'] == option
        assert direct['options'] == {name: settings['kwargs'][name] for name in direct['options']}
        assert direct['options'] == variant['method_options']
        by_scope = {}
        for scope, value in read(scopes).items():
            series = audited_runtime.decode_lossless(value)
            assert set(series.index) == set(calc.seq2name)
            by_scope[scope] = {name:coeff[key,scope,name] for name in calc.name2seq}
            assert all(math.isclose(float(series.loc[seq]),by_scope[scope][name],rel_tol=1e-12,abs_tol=1e-12)
                       for seq,name in calc.seq2name.items())
        existing[key] = {'execution':'retained authenticated','status':'ok',
                         'grade':direct['diagnostic']['status'],'scopes':by_scope,
                         'annual_status':{scope:previous_status[key,scope] for scope in by_scope},
                         'evidence':ref(result),'scoped_evidence':ref(scopes),'settings':settings}
    keys = adapter.method_inventory()
    assert len(keys)==22 and set(existing).issubset(keys)
    write(RUN/'inputs/execution.json',{'model_id':MODEL.name, 'unit_id':'LME_022',
          'variant_id':variant['variant_id'],'publication_authorized':False, 'pins':pins,
          'flags':flags,'engine':engine,'keys':keys, 'retained':existing})
    print(f'Authenticated exact completed runtime and 3 compatible methods. Running {len(keys)-len(existing)} remaining methods.', flush=True)

def execute(category):
    plan = read(RUN/'inputs/execution.json')
    protected(plan['pins'])
    selected = [key for key in plan['keys'] if key not in plan['retained'] and CATEGORIES[category](key)]
    result = adapter.compute_methods(MODEL/'model.json',plan['flags'],selected,RUN/'outputs'/category,
                                     progress=lambda text: print(text,flush=True),method_timeout=0 if category=='fixed10' else 180)
    protected(plan['pins'])
    assert set(result['methods'])==set(selected)
    print(category, [(key, outcome['status'], outcome.get('reason')) for key,outcome in result['methods'].items()], flush=True)

if __name__=='__main__':
    args=argparse.ArgumentParser()
    args.add_argument('stage',choices=['prepare',*CATEGORIES])
    stage=args.parse_args().stage
    prepare() if stage=='prepare' else execute(stage)

