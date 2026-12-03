"""Aggregate model scenarios with fixed regional catch and draw the combined comparison."""
from __future__ import annotations

from collections import Counter
import csv
import gzip
import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator, MultipleLocator, PercentFormatter
import numpy as np

from freeze_inputs import METHODS, SCOTLAND, STUDY, read_json, write_json
from run_sweep import FLOORS

OUT = STUDY / "results"


def write_csv(name, rows):
    path = OUT / name
    opener = gzip.open if path.suffix == ".gz" else open
    fields = list(dict.fromkeys(k for row in rows for k in row))
    with opener(path, "wt", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def label(app):
    uid, mid, name = app["unit_id"], app["model_id"], app["region"]
    if uid == "LME_022":
        return "North Sea · Scotland" if mid == SCOTLAND else "North Sea · ICES"
    if uid == "LME_014":
        return "Patagonian Shelf · Falkland model"
    if uid == "LME_038":
        return "Indonesian Sea · Java Sea model"
    if uid == "LME_049":
        return "Kuroshio Current · Watari model"
    if uid == "HS_077":
        return "Eastern Tropical Pacific"
    if uid == "HS_071":
        return "Western Central Pacific · Warm Pool"
    if uid in ("EEZ_598", "EEZ_941"):
        return name + " · Warm Pool"
    return name


def pooled_humboldt(model_id, method, detail):
    return (model_id == "Chiaverano2018_detailed_Northern_Humboldt_1995_1998"
            and method == "GE" and detail.get("detritus_resolution") == "pooled_detritus_scaling"
            and detail.get("living_converges") is True
            and detail.get("native_model_input_status") != "FAIL"
            and detail.get("native_ppr_balance_status") in ("OK", "WARN")
            and (detail.get("pooled_detrital_gain") is None or detail["pooled_detrital_gain"] < 1))


def scenario_issue(case, detail, accepted_pool):
    issues = []
    if case["nonfinite_flow_groups"]:
        issues.append("nonfinite biological flow")
    if case["negative_respiration_groups"]:
        issues.append("negative respiration")
    if detail.get("solve_error"):
        issues.append("solve error")
    if not detail["coefficients"]:
        issues.append("unavailable coefficients")
    if detail.get("nonfinite_sppr_entries"):
        issues.append("nonfinite coefficients")
    if detail.get("living_converges") is False or (detail.get("detritus_converges") is False and not accepted_pool):
        issues.append("divergence")
    if detail.get("negative_sppr_entries"):
        issues.append("negative source coefficients")
    if detail["native_status"] in ("FAIL", "ERROR") and not accepted_pool:
        issues.append("diagnostic " + detail["native_status"])
    return " | ".join(issues)


def aggregate(cohort, models):
    regional, model_rows, coefficients, allocations = [], [], [], []
    pairs = cohort["unit_model_applications"]
    for data in models:
        mid = data["model_id"]
        selected = [a for a in pairs if a["model_id"] == mid]
        by_name = {g["group"]: str(g["seq"]) for g in data["groups"]}
        by_seq = {str(g["seq"]): g["group"] for g in data["groups"]}
        base_ppr = {}
        for pair in selected:
            excluded = set(pair.get("excluded_groups", []))
            for g, catch in pair.get("mean_catch_tonnes_by_group", {}).items():
                allocations.append({"unit_id": pair["unit_id"], "model_id": mid, "group": g,
                                    "mean_2015_2018_catch_tonnes": catch, "display_excluded": g in excluded})
        for case in data["scenarios"]:
            floor = case["floor"]
            floor_pct = round(100 * floor, 1)
            for method, detail in case["methods"].items():
                accepted_pool = pooled_humboldt(mid, method, detail)
                issue = scenario_issue(case, detail, accepted_pool)
                qualification = ("Reviewed auto-pooling configuration; engine grade retains the unpooled check"
                                 if accepted_pool else "")
                info = {"model_id": mid, "floor_pct": floor_pct, "method": method,
                        **{k: v for k, v in case.items() if k not in ("floor", "affected_group_state", "methods")},
                        **{k: v for k, v in detail.items() if k != "coefficients"},
                        "comparison_issue": issue, "comparison_qualification": qualification}
                model_rows.append(info)
                values = detail["coefficients"]
                for seq, g in by_seq.items():
                    coefficients.append({"model_id": mid, "floor_pct": floor_pct, "method": method,
                                         "group_seq": seq, "group": g,
                                         **{key: values.get(key, {}).get(seq) for key in ("all", "inner", "PP")}})
                for pair in selected:
                    uid = pair["unit_id"]
                    catch = pair.get("mean_catch_tonnes_by_group", {})
                    excluded = set(pair.get("excluded_groups", []))
                    kept = {g: w for g, w in catch.items() if w > 0 and g not in excluded}
                    valid_mapping = pair["mapping_status"] == "available" and bool(kept) and not (
                        set(catch) - set(by_name) or excluded - set(by_name)
                    )
                    total = values.get("all", {})
                    ppr = None
                    if valid_mapping and all(total.get(by_name[g]) is not None for g in kept):
                        ppr = math.fsum(total[by_name[g]] * catch for g, catch in kept.items()) / 9
                    pairkey = (uid, method)
                    if floor == 0:
                        base_ppr[pairkey] = ppr if ppr is not None and ppr > 0 and not issue else None
                    baseline = base_ppr[pairkey]
                    relative = 100 * (ppr / baseline - 1) if ppr is not None and baseline is not None and not issue else None
                    regional.append({
                        "unit_id": uid, "region": pair["region"], "label": label(pair), "model_id": mid,
                        "floor_pct": floor_pct, "method": method, "diagnostic_status": detail["native_status"],
                        "mapping_status": "available" if valid_mapping else "unavailable",
                        "comparison_issue": issue or ("" if valid_mapping else pair.get("reason", "incompatible mapping")),
                        "comparison_qualification": qualification,
                        "baseline_ppr_tC_per_year": baseline,
                        "ppr_tC_per_year": ppr, "change_pct": relative,
                        "mean_raw_catch_tonnes": pair.get("mean_raw_catch_tonnes"),
                        "mean_mapped_catch_tonnes": pair.get("mean_mapped_catch_tonnes"),
                        "mean_included_catch_tonnes": pair.get("mean_included_catch_tonnes"),
                        "affected_group_count": case["affected_group_count"], "added_BA": case["added_BA"],
                    })
    return regional, model_rows, coefficients, allocations


def plot(regional, cohort, *, detail=False):
    plt.rcParams.update({"font.family": "DejaVu Sans", "axes.spines.top": False,
                         "axes.spines.right": False, "axes.edgecolor": "#a5b0b7",
                         "axes.labelcolor": "#24343d", "xtick.color": "#52636e",
                         "ytick.color": "#52636e", "figure.facecolor": "white"})
    fig, axes = plt.subplots(1, 2, figsize=(15, 10.2))
    fig.subplots_adjust(left=.087, right=.975, bottom=.335, top=.83, wspace=.24)
    labels = list(dict.fromkeys(r["label"] for r in regional))
    colors = plt.get_cmap("tab20").colors
    colors = [colors[i] for i in (*range(0, 20, 2), *range(1, 20, 2))]
    dashes = ["-", "-", "-", "-", "-", "-", "-", "-", "-", "-",
              (0, (4, 1.5)), (0, (4, 1.5)), (0, (4, 1.5)), (0, (4, 1.5)),
              (0, (2, 1.1)), (0, (2, 1.1)), (0, (2, 1.1))]
    handles = []
    changes = [r["change_pct"] for r in regional if r["change_pct"] is not None]
    margin = max(1, (max(changes) - min(changes)) * .045)
    for ax, method, title in zip(axes, METHODS, ("GE-based SPPR", "TE-based SPPR")):
        ax.set_title(title, loc="left", fontsize=16, fontweight="bold", color="#142c39", pad=12)
        ax.axhline(0, color="#536773", lw=0.9, alpha=0.7)
        ax.grid(axis="y", color="#e5ebef", linewidth=.9)
        ax.set_axisbelow(True)
        ax.set_xlim(-.04, 5.07)
        ax.set_xticks(range(6))
        ax.set_xlabel("Minimum gross growth efficiency", fontsize=11, labelpad=8)
        ax.xaxis.set_major_formatter(PercentFormatter(xmax=100, decimals=0))
        ax.yaxis.set_major_formatter(PercentFormatter(xmax=100, decimals=0))
        if detail:
            ax.set_ylim(-10, .5)
            ax.yaxis.set_major_locator(MultipleLocator(2))
        else:
            ax.set_ylim(min(changes) - margin, max(changes) + margin)
            ax.yaxis.set_major_locator(MaxNLocator(nbins=7))
        for j, name in enumerate(labels):
            group = [r for r in regional if r["method"] == method and r["label"] == name]
            x = [r["floor_pct"] for r in group]
            y = [float("nan") if r["change_pct"] is None else r["change_pct"] for r in group]
            ax.plot(x, y, lw=1.75, color=colors[j], ls=dashes[j], alpha=.96)
            if np.isfinite(y[-1]):
                ax.plot(x[-1], y[-1], "o", color=colors[j], ms=3.5, clip_on=False)
            if method == "GE":
                handles.append(Line2D([0], [0], label=name, color=colors[j], lw=2.2, ls=dashes[j]))
    axes[0].set_ylabel("Regional PPR change from own baseline", fontsize=11, labelpad=9)
    main_title = ("Regional PPR sensitivity near the baseline" if detail
                  else "Sensitivity of regional PPR to a minimum growth efficiency")
    fig.text(.087, .944, main_title,
             fontsize=23, color="#142c39", fontweight="bold")
    food_webs, applications = len(cohort["distinct_models"]), len(cohort["unit_model_applications"])
    fig.text(.087, .897, f"2015–2018 mean total catch · All basal sources · {food_webs} food webs, {applications} regional applications",
             fontsize=12, color="#52636e")
    fig.legend(handles=handles, loc="lower left", bbox_to_anchor=(.076, .095),
               ncol=3, frameon=False, fontsize=10.2, columnspacing=2.1, handlelength=2.7,
               labelspacing=.75)
    missing = sum(r["change_pct"] is None for r in regional)
    note = ("0% is the unchanged baseline. The three Warm Pool curves use one food web with different regional catch mixes.")
    if detail:
        note += " Values below −10% extend outside this view."
    if any(r["comparison_qualification"] for r in regional):
        note += "\nHumboldt GE retains the reviewed automatic detritus pooling. The native diagnostic also reports the unpooled divergence."
    if missing:
        note += "\nGaps indicate unavailable or diagnostically failed comparisons."
    fig.text(.087, .049, note, fontsize=9.5, color="#52636e", va="bottom")
    filename = "ge_floor_sensitivity_detail.png" if detail else "ge_floor_sensitivity.png"
    fig.savefig(OUT / filename, dpi=170)
    plt.close(fig)


def main():
    cohort = read_json(STUDY / "inputs/cohort.json.gz")
    models = [read_json(p) for p in sorted(OUT.glob("model_*.json.gz"))]
    assert {m["model_id"] for m in models} == set(cohort["distinct_models"]), "Incomplete distinct model results"
    assert all([r["floor"] for r in m["scenarios"]] == list(FLOORS) for m in models), "Incomplete grid"
    regional, model_rows, coefficients, allocations = aggregate(cohort, models)
    write_csv("regional_ppr.csv", regional)
    write_csv("model_diagnostics.csv", model_rows)
    write_csv("group_coefficients.csv.gz", coefficients)
    write_csv("regional_catch_weights.csv", allocations)
    plot(regional, cohort)
    plot(regional, cohort, detail=True)
    write_json(OUT / "summary.json", {
        "distinct_models": len(models), "regional_applications": len(cohort["unit_model_applications"]),
        "model_floor_combinations": len(model_rows) // len(METHODS), "model_method_rows": len(model_rows),
        "regional_method_rows": len(regional), "group_coefficient_rows": len(coefficients),
        "model_diagnostic_counts": {m: dict(Counter(r["native_status"] for r in model_rows if r["method"] == m))
                                    for m in METHODS},
        "model_scenario_issues": [r for r in model_rows if r["comparison_issue"]],
        "noncomparable_regional_method_rows": sum(r["change_pct"] is None for r in regional),
        "regional_key_floors": [r for r in regional if r["floor_pct"] in (0, .1, 1, 2, 3, 4, 5)],
        "baseline_audits": {m["model_id"]: m["baseline_checks"] for m in models},
        "accelerated_solver_audits": {m["model_id"]: m["acceleration_checks"] for m in models},
    })
    print(f"Plotted {len(regional)} regional values; retained {len(coefficients)} group-method rows")


if __name__ == "__main__":
    main()
