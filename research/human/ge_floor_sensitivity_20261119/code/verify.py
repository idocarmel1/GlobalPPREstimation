"""Independently reconcile the saved intervention and regional results."""
from __future__ import annotations

import csv
import importlib.metadata
import math
import platform
from collections import Counter

from freeze_inputs import METHODS, SCOTLAND, STUDY, read_json, sha, write_json
from run_sweep import FLOORS


def close(a, b):
    return math.isclose(a, b, rel_tol=1e-10, abs_tol=1e-10)


def verify():
    cohort_path = STUDY / "inputs/cohort.json.gz"
    cohort = read_json(cohort_path)
    apps = {(a["unit_id"], a["model_id"]): a for a in cohort["unit_model_applications"]}
    outcomes = {}
    for path in sorted((STUDY / "results").glob("model_*.json.gz")):
        case = read_json(path)
        assert case["model_id"] not in outcomes
        outcomes[case["model_id"]] = case
    assert set(outcomes) == set(cohort["distinct_models"])
    assert len(outcomes) == 15 and len(apps) == 17
    assert sum(key[0] == "LME_022" for key in apps) == 2
    assert sorted(Counter(key[1] for key in apps).values()) == [1] * 14 + [3]
    relative_checks = {}
    budget_checks = 0
    state_checks = 0
    for mid, model in outcomes.items():
        old = {str(g["seq"]): g for g in model["groups"]}
        assert set(model["baseline_checks"]) == set(METHODS)
        for check in model["baseline_checks"].values():
            assert check["match"], (mid, check)
        assert [c["floor"] for c in model["scenarios"]] == list(FLOORS)
        for scenario in model["scenarios"]:
            floor = scenario["floor"]
            affected = {str(g) for g in scenario["affected_groups"]}
            expected = {str(g) for g in model["eligible_group_ids"]
                        if floor and old[str(g)]["P"] < floor * old[str(g)]["Q"]}
            assert affected == expected and len(expected) == scenario["affected_group_count"]
            assert {str(g["seq"]) for g in scenario["affected_group_state"]} == affected
            delta = 0.0
            states = {str(g["seq"]): g for g in scenario["affected_group_state"]}
            for seq, g in old.items():
                if seq not in affected:
                    continue
                now = states[seq]
                assert g["type"] == "Regular"
                for fixed in ("B", "Q", "M0", "predation", "catch", "net_migration", "egestion",
                              "external_mortality", "unrouted_detrital_export"):
                    assert now[fixed] == g[fixed], (mid, floor, seq, fixed)
                assert close(now["P"], floor * now["Q"])
                assert close(now["PB"] * now["B"], now["P"])
                assert close(now["GE"], floor)
                assert close(now["P"] - g["P"], now["BA"] - g["BA"])
                assert close(now["P"] * (1 - now["EE"]), g["M0"])
                assert close(now["Q"], now["P"] + now["R"] + now["egestion"])
                delta += now["P"] - g["P"]
                state_checks += 1
            assert close(delta, scenario["added_BA"])
            budget_checks += 1
            for key, app in apps.items():
                if key[1] != mid or app["mapping_status"] != "available":
                    continue
                for method, diagnostic in scenario["methods"].items():
                    sppr = diagnostic["coefficients"].get("all", {})
                    names = {g["group"]: seq for seq, g in old.items()}
                    excluded = set(app["excluded_groups"])
                    contributions = []
                    for t in app["taxa"]:
                        average = math.fsum(t["annual_tonnes"]) / len(t["annual_tonnes"])
                        if average:
                            for group, weight in t["weights"].items():
                                if group in excluded or not weight:
                                    continue
                                coefficient = sppr.get(names[group])
                                if coefficient is None:
                                    contributions = None
                                    break
                                contributions.append(average * weight * coefficient / 9)
                        if contributions is None:
                            break
                    relative_checks[(*key, round(100 * floor, 1), method)] = (
                        None if contributions is None else math.fsum(contributions)
                    )
    expected = len(apps) * len(FLOORS) * len(METHODS)
    seen = set()
    with (STUDY / "results/regional_ppr.csv").open(encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            key = (row["unit_id"], row["model_id"], float(row["floor_pct"]), row["method"])
            assert key not in seen
            seen.add(key)
            if key in relative_checks:
                total = relative_checks[key]
                if total is None:
                    assert not row["ppr_tC_per_year"]
                else:
                    assert close(total, float(row["ppr_tC_per_year"])), key
            if row["change_pct"]:
                base = float(row["baseline_ppr_tC_per_year"])
                assert close(float(row["change_pct"]), 100 * (float(row["ppr_tC_per_year"]) / base - 1)), key
    assert len(seen) == expected
    scotland = outcomes[SCOTLAND]
    assert not scotland["effective_ee_floor_on"]
    assert [scotland["baseline_checks"][m]["native_status"] for m in METHODS] == ["OK", "WARN"]
    write_json(STUDY / "results/verification.json", {
        "python": platform.python_version(),
        "dependency_versions": {p: importlib.metadata.version(p) for p in
                                ("numpy", "scipy", "pandas", "sympy", "igraph", "openpyxl", "matplotlib")},
        "study_code_sha256": {p.name: sha(p) for p in sorted((STUDY / "code").glob("*.py"))},
        "frozen_cohort_sha256": sha(cohort_path), "baseline_model_method_checks": len(outcomes) * len(METHODS),
        "model_accounting_checks": budget_checks, "affected_group_state_checks": state_checks,
        "regional_rows_checked": len(seen), "regional_totals_independently_rebuilt_from_taxa": len(relative_checks),
        "scotland_baseline_GE_OK_TE_WARN": True,
        "artifacts": {p.name: sha(p) for p in sorted((STUDY / "results").iterdir())
                      if p.is_file() and p.name != "verification.json"},
    })
    print(f"Verified {budget_checks} model scenarios, {state_checks} changed group rows, and {len(seen)} regional rows.")


if __name__ == "__main__":
    verify()
