"""Independently reconcile the published tables against the native model returns."""
from collections import defaultdict
import importlib.util
import math
import os
from pathlib import Path

import pandas as pd

from report_comparison import (COHORT, MASKS, METHODS, NPP_INPUT, OUT, ROOT, STUDY,
                               csv_rows, decode_lossless, read_json, sha, write_json)


def close(actual, expected):
    assert math.isclose(float(actual), float(expected), rel_tol=1e-12, abs_tol=1e-12), (actual, expected)


def verify():
    cohort = read_json(COHORT)
    masks = defaultdict(dict)
    for row in csv_rows(OUT / "group_inclusion.csv"):
        key = row["unit_id"], row["model_id"]
        assert row["group"] not in masks[key]
        masks[key][row["group"]] = (int(row["group_seq"]), float(row["mean_catch_tonnes"]),
                                   row["html_included"] == "True")
    npp = {(r["unit_id"], r["model_id"]): r for r in read_json(NPP_INPUT)["rows"]}
    expected_pairs = {(r["unit_id"], r["model_id"]) for r in cohort["unit_model_applications"]}
    assert set(masks) == set(npp) == expected_pairs
    for app in cohort["unit_model_applications"]:
        groups = masks[app["unit_id"], app["model_id"]]
        assert {g for g, (_, _, included) in groups.items() if not included} == set(app["excluded_groups"])
        for g, catch in app["mean_catch_tonnes_by_group"].items():
            close(groups[g][1], catch)
    result_paths = sorted(OUT.glob("model_*.json.gz"))
    models = {}
    for path in result_paths:
        result = read_json(path)
        mid = result["model_id"]
        assert mid not in models
        assert result["cohort_sha256"] == sha(COHORT)
        assert all(sha(ROOT / name) == digest for name, digest in result["source_sha256"].items())
        assert all(sha(ROOT / "tools/scientific_code/PPREstimation" / name) == digest
                   for name, digest in result["engine_sha256"].items())
        assert result["defaults"] == dict(use_ge_floor=True, ge_floor=.03, use_ee_floor=True,
                                          ee_floor=.1, ee_threshold=.1)
        runtime = result["runtime"]
        ge = decode_lossless(runtime["ge_floor_export"])
        ee = decode_lossless(runtime["ee_floor_ledger"]).external_mortality_export.reindex(ge.index)
        shared = decode_lossless(runtime["external_mortality_export"]).reindex(ge.index)
        pd.testing.assert_series_equal(shared, ge + ee, check_names=False, check_exact=True)
        models[mid] = {"source": result, "totals": {}}
        for method in METHODS:
            for label in ("methods", "current_engine_baseline"):
                detail = result[label][method]
                raw = detail["return"]
                assert raw["type"] == "tuple" and len(raw["items"]) == 4
                assert raw["items"][0]["status"] == detail["native_status"]
                contribution = decode_lossless(raw["items"][1])
                total = contribution.sum(axis=1, skipna=False)
                stored = decode_lossless(detail["coefficients"])["all"]
                pd.testing.assert_series_equal(total, stored, check_exact=True)
                if label == "methods":
                    models[mid]["totals"][method] = total
                else:
                    assert detail["retained_check"]["match"]
    assert set(models) == set(cohort["distinct_models"])

    verified = 0
    for mask in MASKS:
        rows = csv_rows(OUT / f"regional_ppr_{mask}.csv")
        assert len(rows) == len(expected_pairs) * len(METHODS)
        assert {(r["unit_id"], r["model_id"], r["method"]) for r in rows} == {
            (*pair, method) for pair in expected_pairs for method in METHODS}
        for row in rows:
            uid, mid, method = row["unit_id"], row["model_id"], row["method"]
            model = cohort["distinct_models"][mid]
            retained = model["retained"][method]["all"]
            total = models[mid]["totals"][method]
            baseline, current, tonnes = [], [], []
            for group, (seq, catch, included) in masks[uid, mid].items():
                if not catch or (mask == "html_included_groups" and not included):
                    continue
                baseline.append(catch * retained[str(seq) if model["references_by_seq"] else group])
                current.append(catch * total[seq])
                tonnes.append(catch)
            initial, final = math.fsum(baseline) / 9, math.fsum(current) / 9
            mean_npp = npp[uid, mid]["mean_npp_tC_per_year"]
            close(row["mean_mapped_catch_tonnes_used"], math.fsum(tonnes))
            close(row["baseline_ppr_tC_per_year"], initial)
            close(row["new_default_ppr_tC_per_year"], final)
            close(row["mean_npp_tC_per_year"], mean_npp)
            close(row["baseline_ppr_npp_pct"], 100 * initial / mean_npp)
            close(row["new_default_ppr_npp_pct"], 100 * final / mean_npp)
            close(row["ppr_npp_change_percentage_points"], 100 * (final - initial) / mean_npp)
            close(row["change_pct"], 100 * (final / initial - 1))
            verified += 1

    summary = read_json(OUT / "summary.json")
    assert summary["figure_npp_sha256"] == sha(NPP_INPUT)
    html_pages = [ROOT / p for p in summary["html_sha256"]]
    assert all(sha(ROOT / p) == digest for p, digest in summary["html_sha256"].items())
    return result_paths, html_pages, verified


def main():
    model_paths, html_pages, verified = verify()
    evidence = STUDY / "evidence"
    evidence.mkdir(exist_ok=True)
    artifacts = {"frozen_study_cohort": [COHORT], "html_inclusion_sources": html_pages,
                 "frozen_figure_npp": [NPP_INPUT], "native_runtime_and_diagnostics": model_paths,
                 "regional_comparisons": [OUT / f"regional_ppr_{mask}.csv" for mask in MASKS],
                 "group_weights_and_mask": [OUT / "group_inclusion.csv"],
                 "report": [STUDY / "README.md", OUT / "ppr_npp_table.md"],
                 "plot": [OUT / "regional_ppr_change.png"], "summary": [OUT / "summary.json"],
                 "reproduction_code": sorted((STUDY / "code").glob("*.py"))}
    index = evidence / "index.json"
    write_json(index, {
        "schema_version": 1, "run_id": STUDY.name,
        "region_id": "17 exact applications in frozen sensitivity cohort",
        "model_id": "15 distinct food webs in frozen sensitivity cohort",
        "variant_id": "3% GE first; then 0.1 EE below strict 0.1 threshold",
        "source_identity": {"cohort_sha256": sha(COHORT), "figure_npp_sha256": sha(NPP_INPUT)},
        "computational_input_identity": "Per-model source and engine hashes appear in each compressed result",
        "methods": list(METHODS.values()), "required_roles": list(artifacts),
        "artifacts": [{"role": role, "path": Path(os.path.relpath(path, evidence)).as_posix(),
                       "sha256": sha(path), "availability": "present"}
                      for role, paths in artifacts.items() for path in paths],
        "reconciliation": {"native_matrix_and_sink_accounting": True,
                           "all_68_regional_ppr_and_ppr_npp_rows": verified == 68,
                           "retained_baselines_and_actual_html_sources": True},
    })
    checker = ROOT / "tools/skills/paper-to-ppr/scripts/check_evidence.py"
    spec = importlib.util.spec_from_file_location("comparison_evidence_check", checker)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    result = module.check(index)
    write_json(evidence / "completeness.json", result)
    if not result["complete"]:
        raise ValueError(result)
    print(f"{verified} regional rows reconciled, {len(result['verified_artifacts'])} evidence files checked.")


if __name__ == "__main__":
    main()
