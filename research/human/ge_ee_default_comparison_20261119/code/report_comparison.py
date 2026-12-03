"""Weight the same GE/TE solves with two masks and verify the comparison artifacts."""
from collections import Counter, defaultdict
import csv
import json
import math
from statistics import median

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import PercentFormatter

from run_comparison import COHORT, OUT, ROOT, SENSITIVITY, STUDY, METHODS, read_json, sha, write_json
from report import label, pooled_humboldt, scenario_issue
from tools.scientific_helpers.sppr.audited_runtime import decode_lossless


MASKS = ("all_groups", "html_included_groups")
TITLES = {"all_groups": "All groups", "html_included_groups": "HTML-included groups"}
EMPHASIS = {"LME_003", "LME_038"}
NPP_INPUT = STUDY / "inputs/figure_npp.json"
FIGURE_HTML = ROOT.parent / "Figures/fishing_pressure/v01/report.html"


def embedded(path, variable):
    text = path.read_text(encoding="utf-8-sig")
    marker = f"const {variable}="
    return json.JSONDecoder().raw_decode(text, text.index(marker) + len(marker))[0]


def html_masks(applications):
    map_page = ROOT / "interactive_map/index.html"
    trends_page = ROOT / "interactive_map/trends.html"
    sources = {p.relative_to(ROOT).as_posix(): sha(p) for p in (map_page, trends_page)}
    map_units = embedded(map_page, "DB")["network"]["units"]
    trend_units = embedded(trends_page, "SERIES_DB")["units"]
    exclusions = {}
    for app in applications:
        unit, model = app["unit_id"], app["model_id"]
        masks = []
        for units in (map_units, trend_units):
            matches = [m for m in units[unit]["models"] if m["id"] == model]
            if len(matches) != 1:
                raise ValueError(f"HTML lacks a unique exact model for {unit}, {model}")
            masks.append(set(matches[0].get("display_ppr_excluded_group_ids", [])))
        if masks[0] != masks[1]:
            raise ValueError(f"Map and trends HTML masks disagree for {unit}, {model}")
        exclusions[unit, model] = masks[0]
    if any(sha(ROOT / path) != digest for path, digest in sources.items()):
        raise ValueError("Saved HTML changed while reading the masks")
    return exclusions, sources


def catch_weights(app):
    rebuilt = defaultdict(list)
    for row in app["taxa"]:
        mean_catch = math.fsum(row["annual_tonnes"]) / len(app["catch_years"])
        for group, allocation in row["weights"].items():
            rebuilt[group].append(mean_catch * allocation)
    saved = app["mean_catch_tonnes_by_group"]
    if set(saved) != set(rebuilt) or any(
            not math.isclose(tonnes, math.fsum(rebuilt[g]), rel_tol=1e-12, abs_tol=1e-9)
            for g, tonnes in saved.items()):
        raise ValueError(f"Frozen catch weights fail reconciliation: {app['unit_id']}, {app['model_id']}")
    return saved


def npp_denominators(applications):
    """Freeze the parent figure's regional NPP denominator for exact reuse."""
    if NPP_INPUT.exists():
        snapshot = read_json(NPP_INPUT)
        if FIGURE_HTML.is_file() and sha(FIGURE_HTML) != snapshot["source_sha256"]:
            raise ValueError("Parent figure HTML differs from the frozen NPP source")
    else:
        source_hash = sha(FIGURE_HTML)
        records = [row for row in embedded(FIGURE_HTML, "DATA") if row["period"] == "2015-2018"]
        rows = []
        for app in applications:
            unit, model = app["unit_id"], app["model_id"]
            region = [row for row in records if row["unit_id"] == unit]
            exact = [row for row in region if row["model_id"] == model]
            values = {(row["mean_npp_tC"], tuple(row["npp_source_years"])) for row in region}
            if len(values) != 1 or (not exact and unit != "LME_022"):
                raise ValueError(f"Figure NPP is missing or inconsistent for {unit}, {model}")
            mean, years = values.pop()
            if not mean or not math.isfinite(mean) or mean <= 0:
                raise ValueError(f"Figure NPP is unavailable for {unit}, {model}")
            rows.append({"unit_id": unit, "model_id": model, "mean_npp_tC_per_year": mean,
                         "npp_source_years": list(years),
                         "figure_model_ids": sorted({row["model_id"] for row in (exact or region)}),
                         "same_region_npp_reused": not exact})
        if sha(FIGURE_HTML) != source_hash:
            raise ValueError("Parent figure changed while reading NPP")
        snapshot = {"source": "../Figures/fishing_pressure/v01/report.html",
                    "source_sha256": source_hash, "figure_period": "2015-2018", "rows": rows}
        NPP_INPUT.parent.mkdir(exist_ok=True)
        write_json(NPP_INPUT, snapshot)
    by_app = {(row["unit_id"], row["model_id"]): row for row in snapshot["rows"]}
    if len(by_app) != len(snapshot["rows"]) or set(by_app) != {
            (a["unit_id"], a["model_id"]) for a in applications}:
        raise ValueError("Frozen NPP coverage differs from the comparison cohort")
    return by_app


def csv_rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def aggregate(cohort, results, masks, denominators):
    published_baselines = {(r["unit_id"], r["model_id"], r["method"]): r for r in
                           csv_rows(SENSITIVITY / "results/regional_ppr.csv") if float(r["floor_pct"]) == 0}
    comparisons = {name: [] for name in MASKS}
    group_rows = []
    for app in cohort["unit_model_applications"]:
        uid, mid = app["unit_id"], app["model_id"]
        result = results[mid]
        ref_model = cohort["distinct_models"][mid]
        denominator = denominators[uid, mid]
        npp = denominator["mean_npp_tC_per_year"]
        excluded = masks[uid, mid]
        names = {g["group"]: g["seq"] for g in result["completed_prefloor_groups"]}
        catch = catch_weights(app)
        if app["mapping_status"] != "available" or (excluded | catch.keys()) - names.keys():
            raise ValueError(f"Saved names or catch do not align for {uid}, {mid}")
        for group, seq in names.items():
            group_rows.append({"unit_id": uid, "model_id": mid, "group_seq": seq, "group": group,
                               "mean_catch_tonnes": catch.get(group, 0),
                               "html_included": group not in excluded})
        for method in METHODS:
            detail = result["methods"][method]
            precheck = result["current_engine_baseline"][method]["retained_check"]
            accepted_pool = pooled_humboldt(mid, method, detail)
            issue = scenario_issue(result["accounting"], detail, accepted_pool)
            old_row = published_baselines[uid, mid, method]
            if old_row["comparison_issue"]:
                issue = f"Retained baseline: {old_row['comparison_issue']}" + (f" | {issue}" if issue else "")
            solved = decode_lossless(detail["coefficients"]).get("all", {})
            retained = ref_model["retained"][method]["all"]
            baseline = {g: retained.get(str(seq) if ref_model["references_by_seq"] else g)
                        for g, seq in names.items()}

            for mask in MASKS:
                keeps = {g: w for g, w in catch.items() if w > 0 and
                         (mask == "all_groups" or g not in excluded)}
                if not keeps or any(baseline[g] is None for g in keeps):
                    raise ValueError(f"Missing retained baseline coverage for {uid}, {mid}, {method}, {mask}")
                initial = math.fsum(baseline[g] * w for g, w in keeps.items()) / 9
                if (mask == "html_included_groups" and excluded == set(app["excluded_groups"])
                        and not math.isclose(initial, float(old_row["ppr_tC_per_year"]), rel_tol=1e-12)):
                    raise ValueError(f"Included-group baseline does not reproduce sensitivity study for {uid}, {mid}, {method}")
                final = (math.fsum(float(solved[names[g]]) * w for g, w in keeps.items()) / 9
                         if all(names[g] in solved and math.isfinite(solved[names[g]]) for g in keeps) else None)
                change = 100 * (final / initial - 1) if final is not None and initial > 0 else None
                comparisons[mask].append({
                    "unit_id": uid, "region": label(app), "model_id": mid, "method": method,
                    "baseline_ppr_tC_per_year": initial, "new_default_ppr_tC_per_year": final,
                    "change_pct": None if issue else change,
                    "mean_npp_tC_per_year": npp,
                    "npp_source_years": ",".join(map(str, denominator["npp_source_years"])),
                    "baseline_ppr_npp_pct": 100 * initial / npp,
                    "new_default_ppr_npp_pct": 100 * final / npp if final is not None and not issue else None,
                    "ppr_npp_change_percentage_points": 100 * (final - initial) / npp if final is not None and not issue else None,
                    "diagnostic_only_change_pct": change if issue else None,
                    "mean_mapped_catch_tonnes_used": math.fsum(keeps.values()),
                    "baseline_diagnostic": old_row["diagnostic_status"],
                    "new_default_diagnostic": detail["native_status"],
                    "current_engine_reproduced_retained": precheck["match"],
                    "comparison_issue": issue,
                    "qualification": "Reviewed pooling; native grade includes the unpooled divergence check" if accepted_pool else "",
                })
    return comparisons, group_rows


def ratio_table(comparisons):
    order = list(dict.fromkeys((r["unit_id"], r["model_id"], r["region"])
                               for r in comparisons[MASKS[0]]))
    lookup = {(mask, r["unit_id"], r["model_id"], r["method"]): r for mask, rows in comparisons.items()
              for r in rows}
    lines = [
        "# PPR as a share of NPP",
        "",
        "Values are retained baseline → new defaults. Each pair uses the same regional NPP.",
        "",
        "| Regional application | All groups GE | All groups TE | HTML-included GE | HTML-included TE |",
        "|---|---:|---:|---:|---:|",
    ]
    for uid, mid, name in order:
        cells = []
        for mask in MASKS:
            for method in METHODS:
                row = lookup[mask, uid, mid, method]
                after = row["new_default_ppr_npp_pct"]
                suffix = "†" if row["qualification"] else ""
                numeric = "unavailable" if after is None else f"{after:.2f}%"
                cells.append(f"{row['baseline_ppr_npp_pct']:.2f}% → {numeric}{suffix}")
        values = [name, *cells]
        if uid in EMPHASIS:
            values = [f"**{value}**" for value in values]
        lines.append(f"| {' | '.join(values)} |")
    lines.extend(["", "† Humboldt GE uses the reviewed automatic detritus pooling. The native "
                  "diagnostic still reports FAIL for the unpooled recycling test.", ""])
    (OUT / "ppr_npp_table.md").write_text("\n".join(lines), encoding="utf-8")


def chart(comparisons):
    fig, axes = plt.subplots(1, 2, figsize=(14.5, 9), sharex=True, sharey=True)
    fig.subplots_adjust(left=.245, right=.975, top=.855, bottom=.15, wspace=.13)
    colors = {"GE": "#00796b", "TE": "#784990"}
    markers = {"GE": "o", "TE": "D"}
    pairs = list(dict.fromkeys((r["unit_id"], r["model_id"], r["region"])
                               for r in comparisons[MASKS[0]]))
    row_ids = {(uid, mid): i for i, (uid, mid, _) in enumerate(pairs)}
    for ax, mask in zip(axes, MASKS):
        ax.set_title(TITLES[mask], loc="left", fontsize=15, fontweight="bold", pad=13)
        ax.set_axisbelow(True)
        ax.grid(axis="x", color="#dce4e8", linewidth=.8)
        ax.axvline(0, color="#647985", linewidth=1.)
        for i, (uid, _, _) in enumerate(pairs):
            if uid in EMPHASIS:
                ax.axhspan(i - .45, i + .45, color="#e9f4f8", zorder=0)
        for row in comparisons[mask]:
            m = row["method"]
            i = row_ids[row["unit_id"], row["model_id"]] + (-.13 if m == "GE" else .13)
            x = row["change_pct"]
            if x is not None:
                ax.scatter(x, i, s=39, marker=markers[m], edgecolors=colors[m],
                           facecolors="white" if row["qualification"] else colors[m], linewidth=1.4, zorder=3)
            else:
                ax.text(.98, i, f"{m} unavailable", transform=ax.get_yaxis_transform(),
                        ha="right", va="center", color=colors[m], fontsize=7)
        ax.xaxis.set_major_formatter(PercentFormatter(xmax=100, decimals=0))
        ax.set_xlabel("Change from retained baseline", labelpad=9, fontsize=11)
        ax.tick_params(axis="y", length=0, pad=9)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.spines["bottom"].set_color("#b1c0c7")
    axes[0].set_yticks(range(len(pairs)), [name for _, _, name in pairs], fontsize=10)
    axes[0].set_ylim(len(pairs) - .45, -.6)
    for tick, (uid, _, _) in zip(axes[0].get_yticklabels(), pairs):
        if uid in EMPHASIS:
            tick.set_fontweight("bold")
    fig.text(.245, .947, "Regional PPR under the new calculator defaults", fontsize=22,
             fontweight="bold", color="#1b3543")
    fig.text(.245, .906, "3% GE floor, then 0.1 EE floor · 2015–2018 mean total catch",
             fontsize=12, color="#4b6472")
    fig.legend(handles=[Line2D([], [], color=colors[m], marker=markers[m], linestyle="None",
                               label=f"{m}-based PPR") for m in METHODS],
               loc="lower left", bbox_to_anchor=(.239, .061), ncols=2, frameon=False)
    fig.text(.245, .045, "Open marker marks the qualified Humboldt GE comparison under reviewed detritus pooling.",
             fontsize=9, color="#4b6472")
    fig.savefig(OUT / "regional_ppr_change.png", dpi=170, facecolor="white")
    plt.close(fig)


def main():
    cohort = read_json(COHORT)
    files = sorted(OUT.glob("model_*.json.gz"))
    by_model = {result["model_id"]: result for path in files if (result := read_json(path))}
    if set(by_model) != set(cohort["distinct_models"]) or len(files) != len(by_model):
        raise ValueError("Expected one result per frozen food web")
    if any("construction_error" in r or r["cohort_sha256"] != sha(COHORT) for r in by_model.values()):
        raise ValueError("At least one model construction failed or used a different cohort")
    masks, pages = html_masks(cohort["unit_model_applications"])
    denominators = npp_denominators(cohort["unit_model_applications"])
    comparison, groups = aggregate(cohort, by_model, masks, denominators)
    assert all(len(rows) == 2 * len(cohort["unit_model_applications"]) for rows in comparison.values())
    for mask, rows in comparison.items():
        write_csv(OUT / f"regional_ppr_{mask}.csv", rows)
    write_csv(OUT / "group_inclusion.csv", groups)
    ratio_table(comparison)
    chart(comparison)
    checks = [detail["retained_check"] for data in by_model.values()
              for detail in data["current_engine_baseline"].values()]
    if not all(check["match"] for check in checks):
        raise ValueError("Current-engine baseline replay differs from retained coefficients")
    stats = {mask: {m: {"median_pct": median(values), "min_pct": min(values), "max_pct": max(values),
                        "available": len(values)}
                    for m in METHODS if (values := [r["change_pct"] for r in rows
                                        if r["method"] == m and r["change_pct"] is not None])}
             for mask, rows in comparison.items()}
    write_json(OUT / "summary.json", {
        "distinct_food_webs": len(by_model), "regional_applications": len(masks),
        "cohort_sha256": sha(COHORT), "html_sha256": pages,
        "figure_npp_sha256": sha(NPP_INPUT),
        "html_vs_original_study_mask_differences": [
            {"unit_id": a["unit_id"], "model_id": a["model_id"],
             "study_excluded": a["excluded_groups"],
             "html_excluded": sorted(html)}
            for a in cohort["unit_model_applications"]
            if (html := masks[a["unit_id"], a["model_id"]]) != set(a["excluded_groups"])
        ],
        "current_engine_matching_baseline_methods": len(checks),
        "maximum_scaled_baseline_difference": max(
            scope["max_scaled_difference"] for check in checks for scope in check["coefficient_checks"].values()),
        "new_diagnostics": {m: dict(Counter(r["methods"][m]["native_status"] for r in by_model.values()))
                            for m in METHODS},
        "ge_groups": sum(len(r["accounting"]["ge_groups"]) for r in by_model.values()),
        "ee_groups": sum(len(r["accounting"]["ee_groups"]) for r in by_model.values()),
        "comparison_statistics": stats,
    })


if __name__ == "__main__":
    main()
