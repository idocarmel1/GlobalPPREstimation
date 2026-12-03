"""Run GE-floor scenarios on the authenticated effective food webs."""
from __future__ import annotations

import argparse
import copy
import inspect
import textwrap
import time
import warnings
from functools import partial
from types import MethodType

import numpy as np
import pandas as pd

from freeze_inputs import (METHODS, ROOT, STUDY, archived_engine, coverage, read_json,
                           restore_archived, sha, write_json)

FLOORS = tuple(i / 1000 for i in range(51))
FIXED_VECTORS = ("q", "catch", "predation", "net_migration", "immigration", "emigration",
                 "M0", "egestion", "det_export", "external_mortality_export", "_DC",
                 "_det_fate", "_discard_returns")


def scalar(value):
    if isinstance(value, np.generic):
        value = value.item()
    return value if value is None or isinstance(value, (str, bool)) or np.isfinite(value) else None


def load_baseline(model):
    path = ROOT / model["model_path"]
    assert sha(path) == model["model_sha256"]
    if model["kind"] != "audited_adapter":
        calculator = archived_engine({name: ROOT / p for name, p in model["engine"].items()})
        payload = read_json(ROOT / model["runtime"])
        for key in model.get("runtime_keys", []):
            payload = payload[key]
        base = restore_archived(calculator, payload)
        if model["kind"] == "retained_watari":
            flags = model["flags"]
            options = {m: {"TE_option": m, "return_sppr": True} for m in METHODS}
            assert base._det_fate.loc[3].eq(0).all(), "Reviewed seabird routing missing"
            assert base.use_ee_floor == flags["constructor"]["use_ee_floor"]
        elif model["kind"] == "corrected_scotland":
            options = model["options"]
            seabird = base.name2seq["Seabirds"]
            assert base._DC.loc[seabird, seabird] == 0, "Reviewed seabird self-loop remains"
        else:
            flags = model["flags"]
            assert base.use_ee_floor == flags["constructor"]["use_ee_floor"]
            options = {}
            for m in METHODS:
                configured = {**flags.get("diagnostics", {}), **flags.get("methods", {}).get(m, {})}
                options[m] = {k: v for k, v in configured.items() if k in coverage.DET_KEYS or k == "thresholds"}
                options[m].update(TE_option=m, return_sppr=True)
                if m == "TE":
                    options[m]["fix_EE_0_cases"] = True
        return base, options, []
    flags = model["flags"]
    base, _, loader_warnings = coverage._load(path, coverage._constructor(flags, path), flags)
    options = {m: coverage.method_settings(key, flags, path)["kwargs"] for m, key in METHODS.items()}
    return base, options, loader_warnings


def basis_from_fixed_sources(A, names, *, preserve_structural_zeros=False):
    """Solve (I-A_LL) X = A_LB with unit columns at the structural basal sources."""
    if list(A.index) != list(A.columns):
        raise ValueError("Basal elimination requires identical row and column axes")
    unknown = A.index.difference(names, sort=False)
    a = A.to_numpy(dtype=float)
    if not np.isfinite(a).all():
        raise ValueError("Nonfinite entries in the trophic transfer matrix")
    basal = A.index.get_indexer(names)
    if (basal < 0).any() or not np.array_equal(a[basal], np.eye(len(a))[basal]):
        raise ValueError("Basal rows differ from identity")
    block = np.eye(len(unknown)) - A.loc[unknown, unknown].to_numpy(dtype=float)
    source = A.loc[unknown, names].to_numpy(dtype=float)
    values = np.zeros((len(A), len(names)))
    values[basal] = np.eye(len(names))
    consumers = A.index.get_indexer(unknown)
    if preserve_structural_zeros:
        if len(consumers) and np.linalg.cond(block) > 1e12:
            raise ValueError("Trophic feeding block is ill-conditioned")
        # A basal source has exactly zero influence on rows with no directed
        # path to it. Solving on reachable rows preserves those zeros.
        reachable = values.astype(bool)
        edges = a != 0
        for _ in A.index:
            expanded = reachable | (edges @ reachable)
            if np.array_equal(expanded, reachable):
                break
            reachable = expanded
        for j in range(len(names)):
            active = np.flatnonzero(reachable[consumers, j])
            if len(active):
                values[consumers[active], j] = np.linalg.solve(block[np.ix_(active, active)], source[active, j])
    else:
        values[consumers] = np.linalg.solve(block, source)
    if not np.isfinite(values).all():
        raise ValueError("Nonfinite SPPR solution")
    scale = np.maximum(1, np.abs(a) @ np.abs(values))
    if np.max(np.abs(a @ values - values) / scale) > 1e-10:
        raise ValueError("Fixed-source solution failed the trophic equation residual check")
    return pd.DataFrame(values, index=A.index, columns=names)


def numeric_solver(calculator, *, preserve_structural_zeros=False):
    """Keep the pinned method's transfer construction and all detrital accounting."""
    native = calculator.SPPR_new
    source = textwrap.dedent(inspect.getsource(native))
    first = "    A = mat_from_np(A)"
    last = "    L = pd.DataFrame(np.array(L.tolist(), dtype=float), index=new_index, columns=new_columns)"
    if source.count(first) != 1 or source.count(last) != 1:
        raise ValueError("Pinned SPPR_new has an unrecognized nullspace block")
    begin, end = source.index(first), source.index(last) + len(last)
    block = source[begin:end]
    if "L.nullspace()" not in block or ".rref()" not in block:
        raise ValueError("Pinned SPPR_new nullspace anchors are inconsistent")
    replacement = """    source_ids = list(self.get_PP_seq()) + list(self.get_DET_seq()) + list(self.get_Import_seq())
    names = [g for g in A.index if g in source_ids]
    SPPR = _basis_from_fixed_sources(A, names)
    L = A - pd.DataFrame(np.eye(len(A)), index=A.index, columns=A.columns)
"""
    namespace = {**native.__globals__, "_basis_from_fixed_sources": partial(
        basis_from_fixed_sources, preserve_structural_zeros=preserve_structural_zeros)}
    exec(compile(source[:begin] + replacement + source[end:], "<study numeric SPPR_new>", "exec"), namespace)
    return namespace["SPPR_new"]


def budget(calc):
    sink = getattr(calc, "external_mortality_export", pd.Series(0.0, index=calc.p.index))
    production = calc.catch + calc.predation + calc.growth + calc.net_migration + calc.M0 + sink
    return production - calc.p, calc.p + calc.egestion + calc.respiration - calc.q


def candidate_groups(base):
    regular = base._groups_df.index[base._groups_df["trophic_info"] == "Regular"]
    eligible, unusable, nonfeeding = [], [], []
    for g in regular:
        p, q, biomass = base.p[g], base.q[g], base._groups_df.loc[g, "biomass"]
        if q == 0:
            nonfeeding.append(int(g))
        elif np.isfinite([p, q, biomass]).all() and q > 0 and biomass > 0:
            eligible.append(g)
        else:
            unusable.append(int(g))
    return eligible, unusable, nonfeeding


def apply_floor(base, candidates, floor):
    calc = copy.copy(base)
    if not floor:
        return calc, []
    affected = [g for g in candidates if base.p[g] < floor * base.q[g]]
    if not affected:
        return calc, []
    for name in ("p", "growth", "EE", "GE", "respiration", "_groups_df"):
        setattr(calc, name, getattr(base, name).copy(deep=True))
    for g in affected:
        p = floor * base.q[g]
        added = p - base.p[g]
        calc.p[g] = p
        calc.growth[g] += added
        calc.EE[g] = 1 - base.M0[g] / p
        calc.GE[g] = p / base.q[g]
        calc.respiration[g] = base.q[g] - base.egestion[g] - p
        for field, value in {
            "p": p, "pb": p / base._groups_df.loc[g, "biomass"], "biomass_accum": calc.growth[g],
            "ge": calc.GE[g], "ee": calc.EE[g], "respiration": calc.respiration[g],
        }.items():
            calc._groups_df.loc[g, field] = value
    for name in FIXED_VECTORS:
        if getattr(calc, name, None) is not getattr(base, name, None):
            raise AssertionError(f"Fixed runtime field changed: {name}")
    return calc, affected


def ledger(calc, groups):
    return [{
        "seq": int(g), "group": calc.seq2name[g], "type": calc._groups_df.loc[g, "trophic_info"],
        "B": scalar(calc._groups_df.loc[g, "biomass"]),
        **{k: scalar(getattr(calc, name)[g]) for k, name in {
            "P": "p", "Q": "q", "BA": "growth", "R": "respiration", "M0": "M0",
            "predation": "predation", "catch": "catch", "net_migration": "net_migration",
            "egestion": "egestion", "EE": "EE",
        }.items()},
        "external_mortality": scalar(getattr(calc, "external_mortality_export", {}).get(g, 0)),
        "unrouted_detrital_export": scalar(getattr(calc, "det_export", {}).get(g, 0)),
        "PB": scalar(calc._groups_df.loc[g, "pb"]),
        "GE": scalar(calc.p[g] / calc.q[g]) if calc.q[g] > 0 else None,
    } for g in groups]


def audit_budgets(base, calc, affected):
    original_p, original_q = budget(base)
    residual_p, residual_q = budget(calc)
    np.testing.assert_allclose(residual_p, original_p, rtol=0, atol=1e-10, equal_nan=True)
    if affected:
        np.testing.assert_allclose((calc.growth - base.growth)[affected],
                                   (calc.p - base.p)[affected], rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose((calc.p * (1 - calc.EE))[affected], calc.M0[affected],
                                   rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose(residual_q[affected], 0, rtol=0, atol=1e-10)
    required_flows = ["p", "q", "growth", "respiration", "egestion", "predation", "catch",
                       "net_migration", "M0"]
    nonfinite = calc.p.index[~np.isfinite(
        np.stack([getattr(calc, v).reindex(calc.p.index) for v in required_flows])
    ).all(axis=0)].tolist()
    strict, _, _ = calc.is_model_balanced()
    return {
        "affected_group_count": len(affected), "affected_groups": list(map(int, affected)),
        "added_BA": scalar((calc.growth - base.growth).sum()),
        "maximum_production_residual": scalar(residual_p.abs().max()),
        "maximum_consumption_residual": scalar(residual_q.abs().max()),
        "maximum_baseline_consumption_residual_in_affected_groups":
            scalar(original_q[affected].abs().max()) if affected else 0.0,
        "strict_native_model_balance": bool(strict),
        "nonfinite_flow_groups": list(map(int, nonfinite)),
        "negative_respiration_groups": [
            int(g) for g in calc.p.index
            if calc._groups_df.loc[g, "trophic_info"] == "Regular" and calc.respiration[g] < -1e-10
        ],
    }


def solve(calc, options, fast=None):
    work = copy.copy(calc)
    if fast is not None:
        work.SPPR_new = MethodType(fast, work)
    with warnings.catch_warnings(record=True) as messages:
        warnings.simplefilter("always")
        diagnostic, S, A, _ = work.diagnose_sppr(**options)
    return diagnostic, S, A, [str(w.message) for w in messages], getattr(work, "detritus_resolution_info", {})


def scopes(calc, matrix):
    if matrix is None:
        return {}
    imports = set(calc.get_Import_seq())
    pp = set(calc.get_PP_seq())
    return {key: m.sum(axis=1, skipna=False) for key, m in {
        "all": matrix, "inner": matrix.drop(columns=list(imports & set(matrix.columns))),
        "PP": matrix[[s for s in matrix.columns if s in pp]],
    }.items()}


def check_retained(calc, model, method, diag, result):
    if not result:
        raise ValueError(f"{method} baseline returned no coefficients")
    observed = {}
    for scope, values in result.items():
        by_name = {str(g) if model["references_by_seq"] else calc.seq2name[g]:
                   float(v) for g, v in values.items()}
        retained = model["retained"][method][scope]
        if not retained:
            continue
        assert set(by_name) == set(retained), (scope, sorted(set(by_name) ^ set(retained)))
        mismissing = [g for g, v in retained.items() if (v is None) != (not np.isfinite(by_name[g]))]
        assert not mismissing, mismissing
        x = np.array([by_name[g] for g, v in retained.items() if v is not None])
        y = np.array([v for v in retained.values() if v is not None])
        scaled = np.max(np.abs(x - y) / np.maximum(1, np.abs(y))) if x.size else 0
        observed[scope] = {"groups": int(x.size), "max_scaled_difference": float(scaled),
                           "match": bool(np.allclose(x, y, atol=2e-8, rtol=1e-9))}
    return {"coefficient_checks": observed, "native_status": diag["status"],
            "retained_status": model["retained_status"][method],
            "match": bool(observed and all(x["match"] for x in observed.values()))}


def summarize_diag(diagnostic, matrix, resolution):
    divergence = diagnostic["divergence"]
    model_input = diagnostic["model_input"]
    balance = diagnostic.get("balance") or {}
    return {
        "native_status": diagnostic["status"],
        "native_model_input_status": model_input["status"],
        "native_divergence_status": divergence["status"],
        "native_ppr_balance_status": balance.get("status"),
        "living_rho": scalar(divergence.get("rho_living")),
        "detrital_gain": scalar(divergence.get("b")),
        "living_converges": scalar(divergence.get("living_converges")),
        "detritus_converges": scalar(divergence.get("b_converges")),
        "detritus_resolution": diagnostic.get("config", {}).get("method"),
        "pooled_detrital_gain": scalar(resolution.get("collapse_b")) if resolution else None,
        "relative_ppr_budget_gap": scalar(balance.get("rel_gap")),
        "strict_native_ppr_balance": scalar(balance.get("is_balanced")),
        "nonfinite_sppr_entries": int((~np.isfinite(matrix.to_numpy())).sum()) if matrix is not None else None,
        "negative_sppr_entries": int((matrix.to_numpy() < -1e-10).sum()) if matrix is not None else None,
        "minimum_source_coefficient": scalar(matrix.to_numpy().min()) if matrix is not None else None,
        "solve_error": divergence.get("solve_error"),
        "diagnostic_warnings": diagnostic.get("warnings", []),
    }


def agree(native, optimized):
    for a, b in zip(native[1:3], optimized[1:3]):
        if a is None or b is None:
            if a is not b:
                return False
        else:
            if set(a.index) != set(b.index) or set(a.columns) != set(b.columns):
                return False
            if not np.allclose(a, b.reindex(index=a.index, columns=a.columns), atol=2e-8, rtol=1e-9):
                return False
    a, b = native[0], optimized[0]
    return (a["status"] == b["status"]
            and a["divergence"]["living_converges"] == b["divergence"]["living_converges"]
            and a["divergence"]["b_converges"] == b["divergence"]["b_converges"])


def run_model(model, quick):
    started = time.perf_counter()
    base, options, loader_warnings = load_baseline(model)
    eligible, unusable, nonfeeding = candidate_groups(base)
    print(model["model_id"], "loaded", len(base.p), "groups; EE floor", getattr(base, "use_ee_floor", False), flush=True)
    baseline_return, checks = {}, {}
    for m in METHODS:
        baseline_return[m] = solve(base, options[m])
        diagnostic, matrix, *_ = baseline_return[m]
        checks[m] = check_retained(base, model, m, diagnostic, scopes(base, matrix))
    print(model["model_id"], "baseline", checks, round(time.perf_counter() - started, 2), flush=True)
    result = {"model_id": model["model_id"], "baseline_checks": checks, "actual_options": options,
              "loader_warnings": loader_warnings, "effective_ee_floor_on": bool(getattr(base, "use_ee_floor", False)),
              "effective_ee_floor_threshold": scalar(getattr(base, "ee_floor", None)),
              "effective_ee_threshold": scalar(getattr(base, "ee_threshold", None)),
              "groups": ledger(base, base.p.index), "eligible_group_ids": list(map(int, eligible)),
              "unusable_consumer_groups": unusable, "zero_consumption_groups": nonfeeding,
              "scenarios": [], "acceleration_checks": {}}
    if quick or not all(r["match"] for r in checks.values()):
        return result
    highest, affected_at_max = apply_floor(base, eligible, FLOORS[-1])
    native_at_max = {m: solve(highest, opts) for m, opts in options.items()} if affected_at_max else baseline_return
    fast_solvers = {}
    for m in METHODS:
        try:
            fast = numeric_solver(type(base), preserve_structural_zeros=(
                model["model_id"] == "ICES_WGSAM2015_North_Sea_1991"))
            accelerated_baseline = solve(base, options[m], fast)
            accelerated_max = solve(highest, options[m], fast)
            endpoint_matches = [agree(baseline_return[m], accelerated_baseline),
                                agree(native_at_max[m], accelerated_max)]
            if all(endpoint_matches):
                fast_solvers[m] = fast
            result["acceleration_checks"][m] = {"matches_native_at_baseline_and_5pct": endpoint_matches,
                                                "uses_numeric_basis": m in fast_solvers}
        except (ValueError, TypeError, np.linalg.LinAlgError) as exc:
            result["acceleration_checks"][m] = {"uses_numeric_basis": False, "reason": str(exc)}
    for floor in FLOORS:
        calc, affected = apply_floor(base, eligible, floor)
        case = {"floor": floor, **audit_budgets(base, calc, affected),
                "affected_group_state": ledger(calc, affected), "methods": {}}
        for m in METHODS:
            try:
                accelerated_status = None
                if not affected:
                    output, route = baseline_return[m], "retained matching native baseline"
                elif floor == FLOORS[-1]:
                    output, route = native_at_max[m], "native"
                else:
                    fast = fast_solvers.get(m)
                    output, route = solve(calc, options[m], fast), "numeric basis" if fast else "native"
                    diagnostic = output[0]
                    pooled = (diagnostic.get("config", {}).get("method") == "pooled_detritus_scaling"
                              and diagnostic.get("model_input", {}).get("status") != "FAIL"
                              and (diagnostic.get("balance") or {}).get("status") != "FAIL"
                              and diagnostic["divergence"].get("living_converges") is True
                              and not diagnostic["divergence"].get("n_negative_sources"))
                    if fast and (output[1] is None or (diagnostic["status"] == "FAIL" and not pooled)):
                        accelerated_status = {"status": diagnostic["status"],
                                              "warnings": diagnostic.get("warnings", [])}
                        output, route = solve(calc, options[m]), "native fallback"
                diag, S, _, msgs, resolution = output
                case["methods"][m] = {
                    **summarize_diag(diag, S, resolution), "solver": route, "runtime_warnings": msgs,
                    "initial_accelerated_diagnostic": accelerated_status,
                    "coefficients": {key: {str(g): scalar(v) for g, v in values.items()}
                                     for key, values in scopes(calc, S).items()},
                }
            except (ValueError, TypeError, ArithmeticError, np.linalg.LinAlgError) as exc:
                case["methods"][m] = {"native_status": "ERROR", "solve_error": str(exc), "coefficients": {}}
        result["scenarios"].append(case)
    result["elapsed_seconds"] = time.perf_counter() - started
    print(model["model_id"], "completed in", round(result["elapsed_seconds"], 2), "seconds", flush=True)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", help="Exact ID or unique substring")
    parser.add_argument("--shard", type=int, choices=range(4), help="Run one of four batches")
    parser.add_argument("--baseline-only", action="store_true")
    args = parser.parse_args()
    cohort = read_json(STUDY / "inputs/cohort.json.gz")
    selected = [(i, m) for i, m in enumerate(cohort["distinct_models"].values())
                if not args.model or args.model in m["model_id"]]
    if not selected or (args.model and len(selected) != 1):
        parser.error("Expected a model filter that uniquely identifies a model")
    for i, model in selected:
        if args.shard is not None and i % 4 != args.shard:
            continue
        if model["kind"] != "audited_adapter":
            for source in (model["runtime"], *model["engine"].values()):
                if sha(ROOT / source) != cohort["source_sha256"][source]:
                    raise ValueError(f"Frozen baseline input changed: {source}")
        filename = f"{'baseline' if args.baseline_only else 'model'}_{i+1:02d}.json.gz"
        data = run_model(model, args.baseline_only)
        write_json(STUDY / "results" / filename, data)


if __name__ == "__main__":
    main()
