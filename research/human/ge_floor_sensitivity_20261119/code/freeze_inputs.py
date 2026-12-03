"""Freeze signed applications, effective baseline states, and regional catch allocations."""
from __future__ import annotations

import ast
import gzip
import hashlib
import json
import sys
from collections import defaultdict
from pathlib import Path
from zipfile import ZipFile

import numpy as np

STUDY = Path(__file__).resolve().parents[1]
ROOT = STUDY.parents[2]
FIGURE = ROOT.parent / "Figures/fishing_pressure/v01/data"
sys.path.insert(0, str(ROOT))

from tools.project_core.registry.discovery import discover_models, discover_regions
from tools.project_core.validation.researcher_review import read_report
from tools.project_core.workbooks.read_session import ReadSession
from tools.project_core.workbooks.workbooks import overview, records
from tools.scientific_helpers.sppr import method_coverage as coverage
from tools.scientific_helpers.sppr.audited_runtime import decode_lossless
from tools.scientific_helpers.sppr.ppr_scopes import read_health, read_scopes

YEARS = (2015, 2016, 2017, 2018)
METHODS = {"GE": "new_GE", "TE": "new_TE_EEfix"}
SCOTLAND = "22_20251990_East_Coast_of_Scotland_(1991-1995)"
WATARI = "49_2019201301_Watari_Detritus_Pooled_Experiment_(2013)"
SCOTLAND_CORRECTION = "results/diagnostics/2026-11-14_171200_seabird_derived_ba"
ENGINE_FILES = ("PPRCalculator.py", "ModelData.py", "utils.py")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path):
    raw = path.read_bytes()
    return json.loads(gzip.decompress(raw) if path.suffix == ".gz" else raw)


def write_json(path, value):
    payload = json.dumps(value, ensure_ascii=False, allow_nan=False,
                         separators=(",", ":") if path.suffix == ".gz" else None,
                         indent=None if path.suffix == ".gz" else 2).encode("utf-8")
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_bytes(gzip.compress(payload, mtime=0) if path.suffix == ".gz" else payload)
    temp.replace(path)


class Sources:
    def __init__(self):
        self.hashes = {}

    def bind(self, path, expected=None):
        path = path.resolve()
        digest = sha(path)
        if expected is not None and digest != expected:
            raise ValueError(f"Hash mismatch: {path}")
        if self.hashes.setdefault(path, digest) != digest:
            raise ValueError(f"Input changed during acquisition: {path}")
        return path

    def verify(self):
        for path, digest in self.hashes.items():
            if sha(path) != digest:
                raise ValueError(f"Input changed during acquisition: {path}")

    def manifest(self):
        return {relative(p): v for p, v in sorted(self.hashes.items())}


def relative(path):
    return path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else (
        "../" + path.relative_to(ROOT.parent).as_posix()
    )


def discover_signed(sources):
    applications = []
    signed_rejections = []
    for uid, workbook in discover_regions(ROOT).items():
        for mid, path in discover_models(workbook.parent).items():
            report = path.parent / "model_validation/validation.docx"
            if not report.is_file():
                continue
            sources.bind(report)
            with ZipFile(report) as z:
                # The full report parser validates model identity, signature, date and sections.
                xml = z.read("word/document.xml")
            if b"MODEL VALIDATED" not in xml and b"MODEL DISQUALIFIED" not in xml:
                continue
            name, date, report_data = read_report(ROOT, report, mid)
            if report_data.get("verdict") == "MODEL DISQUALIFIED":
                signed_rejections.append({"unit_id": uid, "model_id": mid,
                                          "date": date, "report": relative(report)})
                continue
            sources.bind(path)
            applications.append((uid, workbook, mid, path, report, name, date, report_data))
    return applications, signed_rejections


def mapped_catch(app, figure, figure_index, sources, books):
    uid, workbook, mid, path, report, _, _, signed = app
    u = figure["units"][uid]
    model = next(m for m in u["models"] if m["id"] == mid)
    historic_review = model.get("researcher_review") or {}
    if mid == SCOTLAND:
        exclusions = ["Seabirds", "Seals", "Cetaceans"]
        signed_lines = signed["sections"][2]["rows"][0]["text"].splitlines()
        if not all(g in signed_lines for g in exclusions):
            raise ValueError("Scotland's signed exclusions differ from the audited names")
    else:
        if historic_review["report_sha256"] != sha(report) or historic_review["model_sha256"] != sha(path):
            raise ValueError("Frozen display exclusions no longer match signed report and model")
        exclusions = model.get("display_ppr_excluded_group_ids", [])
    recorded_workbook_hash = figure_index.get((uid, mid), {}).get("workbook_sha256")
    sources.bind(workbook)
    workbook_hash = sources.hashes[workbook.resolve()]
    snapshot_inputs = u["group_inputs"]
    original_catch = {t: [row[snapshot_inputs["years"].index(y)] for y in YEARS]
                      for t, row in zip(snapshot_inputs["taxa"], snapshot_inputs["full_precision_catch"])}
    group_data = model["group_data"]
    names = [g["name"] for g in group_data["groups"]]
    if not model["verified"]:
        raise ValueError("Frozen model mapping was not verified")
    original_mapping = {t: {names[i]: w for i, w in pairs}
                        for t, pairs in zip(snapshot_inputs["taxa"], group_data["mappings"])}
    if mid != SCOTLAND and workbook_hash == recorded_workbook_hash == model["workbook_sha256"]:
        catch, mapping, mapping_source = original_catch, original_mapping, workbook
    else:
        # Resolve the current exact-pair tables by results identity, never the active selection.
        current = books.read(workbook, sheets=["Overview", "Catch"])
        catch = {row["taxon"]: [row[y] for y in YEARS] for row in records(current, "Catch", "Catch")
                 if row["catch_basis"] == "catch"}
        if catch.keys() != original_catch.keys() or any(
            not np.array_equal(catch[t], original_catch[t]) for t in catch
        ):
            raise ValueError("Current 2015–2018 catch differs from the frozen figure")
        mapping_source = (workbook if overview(current).get("results_model_id") == mid
                          else path.parent / "results/regional_snapshot.xlsx")
        matching_book = books.read(mapping_source, sheets=["Overview", "PPR"])
        settings = overview(matching_book)
        if settings.get("results_model_id") != mid or settings.get("results_model_sha256") != sha(path):
            raise ValueError("Mapping workbook has incompatible model/results identity")
        mapping = defaultdict(dict)
        for row in records(matching_book, "PPR", "Matching"):
            if row.get("model_id") != mid or not row.get("group"):
                continue
            t, group, weight = row["taxon"], row["group"], row["weight"]
            if group in mapping[t] or not np.isfinite(weight) or weight < 0:
                raise ValueError(f"Invalid saved mapping: {t}, {group}, {weight}")
            mapping[t][group] = weight
        for t, old in original_mapping.items():
            actual = mapping.get(t, {})
            if old.keys() != actual.keys() or any(abs(w - actual[g]) > 1e-12 for g, w in old.items()):
                raise ValueError(f"Current exact-model mapping differs from frozen figure for {t}")
    group_tonnes = defaultdict(float)
    audit_rows = []
    for taxon, amounts in catch.items():
        if any(v is None or not np.isfinite(v) or v < 0 for v in amounts):
            raise ValueError(f"Missing or invalid catch for {taxon}")
        mean = sum(amounts) / len(YEARS)
        weights = mapping.get(taxon, {})
        if weights and not np.isclose(sum(weights.values()), 1, rtol=0, atol=1e-8):
            raise ValueError(f"Saved mapping weights do not sum to 1 for {taxon}")
        audit_rows.append({"taxon": taxon, "annual_tonnes": amounts, "weights": weights})
        for group, weight in weights.items():
            group_tonnes[group] += mean * weight
    for name in exclusions:
        if name not in names:
            raise ValueError(f"Signed display exclusion lacks an exact group: {name}")
    return {
        "unit_id": uid, "region": u["name"], "model_id": mid,
        "mapping_status": "available", "mapping_source": relative(mapping_source),
        "mapping_source_sha256": sha(mapping_source), "catch_source": relative(workbook),
        "catch_source_sha256": workbook_hash, "catch_years": YEARS,
        "frozen_figure_workbook_sha256": recorded_workbook_hash,
        "figure_workbook_bytes_match": workbook_hash == recorded_workbook_hash if recorded_workbook_hash else None,
        "figure_mapping_and_catch_slice_match": True,
        "excluded_groups": exclusions, "taxa": audit_rows,
        "mean_raw_catch_tonnes": sum(sum(a) / len(YEARS) for a in catch.values()),
        "mean_mapped_catch_tonnes": sum(group_tonnes.values()),
        "mean_included_catch_tonnes": sum(v for g, v in group_tonnes.items() if g not in exclusions),
        "mean_catch_tonnes_by_group": dict(group_tonnes),
    }


def bind_config(path, flags, sources):
    for p in coverage._engine_paths(flags, path).values():
        sources.bind(p)
    for resolver in (coverage._calculation_engine_path, coverage._derivative_engine_path):
        p = resolver(flags, path)
        if p is not None:
            sources.bind(p)
    for record in flags.get("configuration_evidence", []):
        sources.bind(path.parent / record["relative_path"], record["sha256"])
    replay = flags.get("audited_replay", {})
    for label in ("runtime", "provenance"):
        if label in replay:
            info = replay[label]
            sources.bind(path.parent / info["relative_path"], info["sha256"])

def direct_flags(path, flags, sources):
    replay = flags.get("audited_replay", {})
    optimization = replay.get("ew_e_optimized")
    if optimization is None:
        return flags
    base = sources.bind(coverage._calculation_engine_path(flags, path), optimization["base_sha256"])
    derivative = sources.bind(path.parent / optimization["relative_path"], optimization["sha256"])
    # Verify that omitting the archived EwE path optimization leaves every
    # operation outside SPPR_EwE, including the GE/TE direct code, identical.
    def direct_ast(source):
        tree = ast.parse(source.read_text(encoding="utf-8-sig"))
        cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "PPRCalculator")
        cls.body = [n for n in cls.body if not isinstance(n, ast.FunctionDef) or n.name != "SPPR_EwE"]
        return ast.dump(tree)
    if direct_ast(base) != direct_ast(derivative):
        raise ValueError("EwE derivative differs in code outside the unused SPPR_EwE method")
    return {**flags, "audited_replay": {k: v for k, v in replay.items() if k != "ew_e_optimized"}}


def archived_engine(paths):
    # Native dependencies imported under isolated aliases, as in the shared adapter.
    sys.path.insert(0, str(coverage.ENGINE))
    prefix = "_ge_baseline_" + "_".join(sha(paths[n])[:16] for n in ENGINE_FILES)
    modeldata = coverage._isolated_module(paths["ModelData.py"], prefix + "_model", {})
    utility = coverage._isolated_module(paths["utils.py"], prefix + "_utils", {})
    return coverage._isolated_module(
        paths["PPRCalculator.py"], prefix, {"ModelData": modeldata, "utils": utility}
    ).PPRCalculator


def restore_archived(calculator, payload):
    ancillary = {"_model", "balanced_model", "detritus_resolution_info"}
    if payload.get("type") == "dict":
        payload = {**payload, "items": [[k, v] for k, v in payload["items"] if k not in ancillary]}
    else:
        payload = {k: v for k, v in payload.items() if k not in ancillary}
    state = decode_lossless(payload)
    calc = calculator.__new__(calculator)
    calc.__dict__.update(state)
    calc.n_groups = len(calc._groups_df)
    return calc


def baseline_reference(path, sources):
    model = path.parent
    mid = model.name
    if mid == SCOTLAND:
        run = model / SCOTLAND_CORRECTION
        meta = read_json(sources.bind(run / "run_manifest.json"))
        assert meta["canonical_model_sha256"] == sha(path)
        assert meta["use_ee_floor"] is False
        verification = read_json(sources.bind(run / "qa/verification.json"))
        assert verification["ba_recomputed_count"] == 13 and not verification["failures"]
        paths = {}
        for name in ENGINE_FILES:
            key = next(k for k in meta["source_hashes"] if k.endswith("/" + name))
            paths[name] = sources.bind(run / key, meta["source_hashes"][key])
        references, retained_status = {}, {}
        for method in METHODS:
            summary = read_json(sources.bind(run / f"outputs/corrected_{method}_summary.json"))
            data = read_json(sources.bind(run / f"outputs/corrected_{method}_scopes.json"))
            references[method] = decode_lossless(data)
            retained_status[method] = summary["status"]
        runtime = sources.bind(run / "inputs/runtime_state_corrected.json", meta["runtime_corrected_sha256"])
        return {
            "kind": "corrected_scotland", "runtime": relative(runtime),
            "engine": {k: relative(p) for k, p in paths.items()},
            "retained_status": retained_status, "references_by_seq": True,
            "options": {m: {**meta["method_options"], "TE_option": m, "return_sppr": True} for m in METHODS},
            "retained": {m: {s: dict(v) for s, v in scopes.items()} for m, scopes in references.items()},
            "ee_floor": False, "identity_proof": relative(run / "run_manifest.json"),
        }

    manifest_path = sources.bind(model / "results/result_manifest.json")
    manifest = read_json(manifest_path)
    assert manifest["canonical_model_sha256"] == sha(path)
    flags = manifest["effective_flags"]
    restored_paths = {}
    for name in ENGINE_FILES:
        expected = flags["engine_source_hashes"].get(name)
        if name in flags["engine_sources"] or expected is None or sha(coverage.ENGINE / name) == expected:
            continue
        p = model / "results/diagnostics/method_coverage/deterministic_completion_20261114/executed_dependencies" / name
        sources.bind(p, expected)
        restored_paths[name] = p.relative_to(model).as_posix()
    if restored_paths:
        flags = {**flags, "engine_sources": {**flags["engine_sources"], **restored_paths}}
    flags = direct_flags(path, flags, sources)
    bind_config(path, flags, sources)
    source_book = sources.bind(model / "sppr_source.xlsx", manifest["coefficient_source_sha256"])
    scopes = read_scopes(source_book)
    health = read_health(source_book)
    retained = {method: {scope: {group: row[cols.index(key)] for group, row in values.items()}
                         for scope, (cols, values) in scopes.items()}
                for method, key in METHODS.items()}
    base = {"flags": flags, "kind": "audited_adapter", "retained": retained,
            "rebound_archived_dependencies": restored_paths,
            "retained_status": {m: health.get(m, {}).get("status") for m in METHODS},
            "references_by_seq": False, "identity_proof": relative(manifest_path),
            "coefficient_reference": relative(source_book)}
    if mid == WATARI:
        # This reviewed variant explicitly exported seabird mortality and egestion.
        ref = flags["runtime_initialization"]["initial_runtime"]
        runtime = sources.bind(model / ref["path"], ref["sha256"])
        base.update(kind="retained_watari", runtime=relative(runtime),
                    engine={k: relative(model / flags["engine_sources"][k]) for k in ENGINE_FILES})
    elif not flags.get("audited_replay") and "ee_floor_migration" in manifest:
        # The original migration persisted its exact post-floor state. The
        # newer generic loader correctly declines to claim AST equivalence.
        ref = manifest["ee_floor_migration"]["runtime_evidence"]
        runtime = sources.bind(model / "results/diagnostics" / ref["path"], ref["sha256"])
        state = read_json(runtime)
        assert state["requested_flags"]["constructor"] == flags["constructor"]
        paths = coverage._engine_paths(flags, path)
        calculation = coverage._calculation_engine_path(flags, path)
        assert sha(calculation) == manifest["code_identity"]["calculation/PPRCalculator.py"]
        engine = {k: relative(paths[k]) for k in ENGINE_FILES}
        engine["PPRCalculator.py"] = relative(calculation)
        base.update(kind="retained_migration", runtime=relative(runtime),
                    runtime_keys=["after_runtime"], engine=engine)
    return base


def main():
    sources = Sources()
    books = ReadSession()
    figure_path = sources.bind(FIGURE / "source_snapshot.json.gz")
    figure = read_json(figure_path)
    figure_index = {(c["unit_id"], c["model_id"]): c
                    for c in read_json(sources.bind(FIGURE / "manifest.json"))["checks"]}
    applications, rejections = discover_signed(sources)
    models, pairs = {}, []
    for app in applications:
        uid, workbook, mid, path, report, name, date, review = app
        print(uid, mid, flush=True)
        review_record = {"report": relative(report), "report_sha256": sha(report),
                         "reviewer": name, "review_date": date, "signed_sections": review["sections"][:3]}
        try:
            allocation = mapped_catch(app, figure, figure_index, sources, books)
        except (KeyError, ValueError, FileNotFoundError) as exc:
            allocation = {"unit_id": uid, "region": figure["units"].get(uid, {}).get("name", uid),
                          "model_id": mid, "mapping_status": "unavailable", "reason": str(exc)}
        pairs.append({**review_record, **allocation, "canonical_model": relative(path),
                      "canonical_model_sha256": sha(path)})
        old = models.get(mid)
        if old is not None:
            if sha(path) != old["model_sha256"]:
                raise ValueError(f"Distinct model bytes under shared ID: {mid}")
            # Independently bind each regional copy's flags and direct coefficients.
            other = baseline_reference(path, sources)
            if old["retained"] != other["retained"]:
                raise ValueError(f"Shared model copies have different retained direct coefficients: {mid}")
            for key in ("constructor", "diagnostics", "methods", "engine_source_hashes",
                        "calculation_engine_sha256"):
                if old["flags"].get(key) != other["flags"].get(key):
                    raise ValueError(f"Regional copies disagree on the effective {key}: {mid}")
            if old["flags"]["audited_replay"]["runtime"]["sha256"] != other["flags"]["audited_replay"]["runtime"]["sha256"]:
                raise ValueError(f"Shared model copies have different recorded runtime bytes: {mid}")
            continue
        baseline = baseline_reference(path, sources)
        models[mid] = {"model_id": mid, "model_path": relative(path),
                       "model_sha256": sha(path), **baseline}
    sources.verify()
    books.assert_unchanged()
    write_json(STUDY / "inputs/cohort.json.gz", {
        "unit_model_applications": pairs, "distinct_models": models, "signed_rejections": rejections,
        "source_sha256": sources.manifest(), "figure_role": "historical snapshot checked against relevant live inputs",
        "catch_years": YEARS, "verified_workbooks": {
            p.relative_to(ROOT).as_posix(): v for p, v in books._hashes.items()
        }})
    print(f"Frozen {len(models)} models across {len(pairs)} applications", flush=True)


if __name__ == "__main__":
    main()
