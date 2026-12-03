"""Replay the sensitivity cohort with the current calculator's two floor defaults."""
import argparse
import copy
from datetime import datetime, timezone
import inspect
import sys
import traceback
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

STUDY = Path(__file__).resolve().parents[1]
SENSITIVITY = STUDY.with_name("ge_floor_sensitivity_20261119")
sys.path.insert(0, str(SENSITIVITY / "code"))

from run_sweep import budget, check_retained, ledger, load_baseline, scopes, summarize_diag
from freeze_inputs import ENGINE_FILES, METHODS, ROOT, coverage, read_json, sha, write_json

sys.path.insert(0, str(coverage.ENGINE))
from PPRCalculator import PPRCalculator

OUT = STUDY / "results"
COHORT = SENSITIVITY / "inputs/cohort.json.gz"


def input_hashes(model, cohort):
    path = ROOT / model["model_path"]
    if sha(path) != model["model_sha256"]:
        raise ValueError(f"Canonical input changed: {model['model_path']}")
    if model["kind"] != "audited_adapter":
        sources = [ROOT / p for p in (model["runtime"], *model["engine"].values())]
    else:
        flags = model["flags"]
        sources = [coverage._engine_paths(flags, path)[name] for name in ENGINE_FILES]
        sources += [p for resolver in (coverage._calculation_engine_path, coverage._derivative_engine_path)
                    if (p := resolver(flags, path)) is not None]
        sources += [path.parent / entry["relative_path"] for name, entry in
                    flags.get("audited_replay", {}).items() if name in ("runtime", "provenance")]
    hashes = {p.relative_to(ROOT).as_posix(): sha(p) for p in {path, *sources}}
    for name, digest in hashes.items():
        if cohort["source_sha256"].get(name) != digest:
            raise ValueError(f"Frozen baseline input differs or is unrecorded: {name}")
    return hashes


def run_methods(calculator, options, model=None):
    methods = {}
    for method in METHODS:
        work = copy.copy(calculator)
        try:
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter("always")
                returned = work.diagnose_sppr(**options[method])
            diagnostic, sppr, _, _ = returned
            summary = summarize_diag(diagnostic, sppr, getattr(work, "detritus_resolution_info", {}))
            totals = scopes(calculator, sppr)
            methods[method] = {
                **summary, "runtime_warnings": [str(w.message) for w in caught],
                "return": coverage.encode_lossless(returned),
                "coefficients": coverage.encode_lossless(totals),
            }
            if model is not None:
                try:
                    methods[method]["retained_check"] = check_retained(work, model, method, diagnostic, totals)
                except (ValueError, AssertionError) as error:
                    methods[method]["retained_check"] = {"match": False, "reason": str(error)}
        except Exception:
            methods[method] = {"native_status": "ERROR", "solve_error": traceback.format_exc(),
                               "return": None, "coefficients": {}}
        print(f"  {method} {methods[method]['native_status']}", flush=True)
    return methods


def accounting(before, after):
    ge_export = after.ge_floor_export
    ee_export = after.ee_floor_ledger.external_mortality_export
    previous_m0 = after.M0_before_floor
    living = after._groups_df.index[after._groups_df.trophic_info.isin(("Regular", "PP"))]
    consumers = after._groups_df.index[after._groups_df.trophic_info.eq("Regular")]
    fixed = ("catch", "predation", "immigration", "emigration", "net_migration", "egestion",
             "_DC", "_det_fate", "_discard_returns")
    for name in fixed:
        left, right = getattr(before, name, None), getattr(after, name, None)
        if isinstance(left, pd.DataFrame):
            pd.testing.assert_frame_equal(left, right, check_exact=True)
        elif isinstance(left, pd.Series):
            pd.testing.assert_series_equal(left, right, check_exact=True)
        elif left is not right:
            raise ValueError(f"Unexpected change in {name}")
    for name in ("q", "growth"):
        pd.testing.assert_series_equal(getattr(before, name).loc[living], getattr(after, name).loc[living],
                                       check_exact=True)
    pd.testing.assert_series_equal(before._groups_df.biomass, after._groups_df.biomass, check_exact=True)
    pd.testing.assert_series_equal(before.M0, previous_m0, check_exact=True)
    np.testing.assert_allclose((after.p - before.p).loc[living], ge_export.loc[living], rtol=1e-12, atol=1e-10)
    np.testing.assert_allclose(previous_m0 - after.M0, ee_export, rtol=1e-12, atol=1e-10)
    np.testing.assert_allclose(after.external_mortality_export, ge_export.add(ee_export), rtol=1e-12, atol=1e-10)
    initial_prod, _ = budget(before)
    final_prod, final_consumption = budget(after)
    np.testing.assert_allclose((final_prod - initial_prod).loc[living], 0, rtol=0,
                               atol=max(1., float(after.p.loc[living].abs().max())) * 1e-12)
    fields = ("p", "q", "growth", "M0", "respiration", "egestion", "external_mortality_export")
    bad = [int(g) for g in after.p.index if not np.isfinite([getattr(after, f).loc[g] for f in fields]).all()]
    return {
        "ge_groups": [int(g) for g in ge_export.index[ge_export.gt(0)]],
        "ee_groups": [int(g) for g in ee_export.index[ee_export.gt(0)]],
        "ge_export": float(ge_export.sum()), "ee_export": float(ee_export.sum()),
        "shared_export": float(after.external_mortality_export.sum()),
        "maximum_production_residual": float(final_prod.abs().max()),
        "maximum_consumption_residual": float(final_consumption.abs().max()),
        "strict_model_balance": bool(after.is_model_balanced()[0]),
        "negative_respiration_groups": [int(g) for g in consumers if after.respiration[g] < -1e-10],
        "nonfinite_flow_groups": bad,
        "detritus_stock_residuals": {str(g): float(after.growth[g]) for g in after.get_DET_seq()},
    }


def run_one(model, cohort, number):
    hashes = input_hashes(model, cohort)
    historical, options, notices = load_baseline(model)
    retained_runtime = PPRCalculator.from_dict(historical.__dict__)
    pre_floor = copy.deepcopy(retained_runtime)
    pre_floor._restore_floor_baseline()
    defaults = {name: inspect.signature(PPRCalculator.from_modeldata).parameters[name].default
                for name in ("use_ge_floor", "ge_floor", "use_ee_floor", "ee_floor", "ee_threshold")}
    if defaults != dict(use_ge_floor=True, ge_floor=.03, use_ee_floor=True, ee_floor=.1, ee_threshold=.1):
        raise ValueError(f"Current floor defaults differ from the requested comparison: {defaults}")
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        after = PPRCalculator.from_dict(historical.__dict__, **defaults)
    checks = accounting(pre_floor, after)
    print(f"{number:02d} {model['model_id']} | {len(checks['ge_groups'])} GE, "
          f"{len(checks['ee_groups'])} EE | current engine on retained state", flush=True)
    old_state = run_methods(retained_runtime, options, model)
    print("  Current defaults", flush=True)
    new_state = run_methods(after, options)
    if input_hashes(model, cohort) != hashes:
        raise ValueError("Baseline source changed during execution")
    return {
        "model_id": model["model_id"], "source_sha256": hashes, "cohort_sha256": sha(COHORT),
        "engine_sha256": {name: sha(coverage.ENGINE / name) for name in ENGINE_FILES},
        "recorded_baseline_floor": {
            key: getattr(historical, key, None) for key in ("use_ee_floor", "ee_floor", "ee_threshold")
        },
        "defaults": defaults, "options": options, "loader_notices": notices,
        "default_initialization_warnings": [str(w.message) for w in caught],
        "accounting": checks, "completed_prefloor_groups": ledger(pre_floor, pre_floor.p.index),
        "runtime": coverage._runtime(after), "methods": new_state, "current_engine_baseline": old_state,
        "executed_utc": datetime.now(timezone.utc).isoformat(),
        "environment": {"python": sys.version, "numpy": np.__version__, "pandas": pd.__version__},
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--shard", type=int, choices=range(3))
    args = parser.parse_args()
    cohort = read_json(COHORT)
    OUT.mkdir(exist_ok=True)
    for number, model in enumerate(cohort["distinct_models"].values(), 1):
        if args.shard is not None and (number - 1) % 3 != args.shard:
            continue
        try:
            result = run_one(model, cohort, number)
        except Exception:
            result = {"model_id": model["model_id"], "construction_error": traceback.format_exc()}
            print(f"{number:02d} {result['model_id']}\n{result['construction_error']}", flush=True)
        write_json(OUT / f"model_{number:02d}.json.gz", result)


if __name__ == "__main__":
    main()
