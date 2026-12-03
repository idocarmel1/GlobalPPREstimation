"""Reproduce the common-catch pressure panels from read-only project inputs."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

STUDY = Path(__file__).resolve().parents[1]
ROOT = STUDY.parents[2]
sys.path.insert(0, str(ROOT))
from tools.project_core.workbooks.workbooks import finite, numeric_status, overview, read_book, records

REGIONS = {"LME_022": "north", "LME_003": "california", "LME_014": "patagonia"}
METHODS = {"ge": "new_GE", "te": "new_TE_EEfix", "chain": "simple trophic chain", "sppr95": "SPPR_1995_TE0.1"}
YEARS = list(range(1998, 2020))
PRODUCT = "ens_median_tC_yr"


def save_csv(path, items):
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(items[0]))
        writer.writeheader()
        writer.writerows(items)


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def same(a, b):
    return (a is None and b is None) or (finite(a) and finite(b) and math.isclose(a, b, rel_tol=3e-12, abs_tol=1e-7))


def only(rows):
    row, = rows
    return row


def extract(unit, project, central_sha):
    output = STUDY / "data" / REGIONS[unit]
    output.mkdir(parents=True, exist_ok=True)
    path = ROOT / "regions" / "LME" / unit / f"{unit}.xlsx"
    hashes = {path: digest(path), ROOT / "Project.xlsx": central_sha}
    book = read_book(path, sheets=["Overview", "Catch", "Classic PPR", "Selected model groups", "PPR", "NPP", "PPR–NPP"])
    o = overview(book)
    model_id = o["selected_model_id"]
    assert o["results_model_id"] == model_id
    central = only(r for r in records(project, "Models & coverage", "Models") if r["unit_id"] == unit and r["selected"])
    model = path.parent / o["model_path"]
    assert model_id == central["model_id"] and model == ROOT / central["model_path"]
    manifest_path = model.parent / "results/result_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
    review = ROOT / central["validation_report_path"]
    for tracked in (model, manifest_path, review):
        hashes[tracked] = digest(tracked)
    assert hashes[path] == manifest["snapshot_sha256"]
    assert hashes[model] == central["reviewed_model_sha256"] == o["results_model_sha256"] == manifest["canonical_model_sha256"]
    assert central["researcher_review_status"] == "Validated by researcher" and hashes[review] == central["validation_report_sha256"]
    signed = json.loads(central["researcher_review_summary"])
    geographic_review = only(section for section in signed["sections"] if section["heading"] == "Geographic fit")
    geo = model.parent / "model_validation/evidence/geography/geographic_assessment.json"
    if geo.exists():
        hashes[geo] = digest(geo)
    excluded = set(signed["excluded_group_ids"])
    catch_rows = [r for r in records(book, "Catch", "Catch") if r["catch_basis"] == "catch"]
    catches = {r["taxon"]: r for r in catch_rows}
    assert len(catches) == len(catch_rows)
    mapping = defaultdict(list)
    for r in records(book, "PPR", "Matching"):
        assert r["model_id"] == model_id
        if r["group"] and r["weight"]:
            mapping[r["taxon"]].append((r["group"], r["weight"]))
    groups = {(r["method"], r["group"]): r["sppr"] for r in records(book, "Selected model groups", "Group SPPR")
              if r["model_id"] == model_id and r["scope"] == "all"}
    assert excluded.issubset({g for _, g in groups})
    model_taxa = records(book, "PPR", "Taxon SPPR")
    den = only(r for r in records(book, "NPP", "NPP") if r["method"] == PRODUCT)
    assert all(den.get(y) is None for y in range(1950, 1998))
    provenance = {int(r["year"]): r for r in records(book, "NPP", "Provenance")}
    save_csv(output / "npp_provenance.csv", [provenance[y] for y in YEARS])

    coefficients, method_info = {}, {}
    checks = 0
    for key, method in METHODS.items():
        simple = key == "chain"
        sheet = "Classic PPR" if simple else "PPR"
        annual = {r["metric"]: r for r in records(book, sheet, "Annual")
                  if r["model_id"] == (None if simple else model_id) and r["scope"] == "all" and r["method"] == method
                  and r["catch_basis"] == "catch" and r["unidentified"] == "method"}
        ratio = only(r for r in records(book, "PPR–NPP", "Ratios") if r["model_id"] == (None if simple else model_id)
                     and r["scope"] == "all" and r["method"] == method and r["catch_basis"] == "catch"
                     and r["unidentified"] == "method" and r["npp_method"] == PRODUCT)
        status = annual["ppr"]["status"]
        assert numeric_status(status)
        raw = records(book, sheet, "Taxa") if simple else [
            r for r in model_taxa if r["model_id"] == model_id and r["scope"] == "all" and r["method"] == method]
        coefficients[key] = {r["taxon"]: r["sppr"] for r in raw if finite(r["sppr"])}
        coeff = coefficients[key]
        for y in YEARS:
            valid = [t for t in coeff if finite(catches[t][y])]
            wet = math.fsum(catches[t][y] * coeff[t] for t in valid) if valid else None
            covered = math.fsum(catches[t][y] for t in valid) if valid else None
            saved_ratio = 100 * wet / 9 / den[y] if finite(wet) and finite(den[y]) and den[y] > 0 else None
            assert same(wet, annual["ppr"][y]) and same(covered, annual["covered_catch"][y])
            assert same(saved_ratio, ratio[y]), (unit, method, y)
            checks += 1
        info = {"method": method, "annual_status": status, "source_table": sheet + " / Annual"}
        if not simple:
            record = manifest["method_coverage"]["methods"][method]
            assert record["annual_status"]["all"] == status
            evidence = model.parent / "results/diagnostics" / record["evidence"]["path"]
            hashes[evidence] = digest(evidence)
            assert hashes[evidence] == record["evidence"]["sha256"]
            for (mk, group), v in groups.items():
                if mk == method:
                    assert same(v, record["scopes"]["all"][group])
            info.update(settings=record["settings"], direct_diagnostics=record["diagnostics"],
                        evidence=evidence.relative_to(ROOT).as_posix())
        method_info[key] = info

    support_rows = []
    common = set.intersection(*(set(c) for c in coefficients.values()))
    for t, cr in sorted(catches.items()):
        pairs = mapping[t]
        if pairs:
            assert math.isclose(math.fsum(w for _, w in pairs), 1, abs_tol=1e-8, rel_tol=0)
        kept = [(g, w) for g, w in pairs if g not in excluded]
        weight = math.fsum(w for _, w in kept)
        supported = t in common and weight > 0
        row = dict(taxon=t, common_support=int(supported), retained_catch_fraction=weight,
                   missing_methods="|".join(k for k, coeff in coefficients.items() if t not in coeff),
                   excluded_groups="|".join(g for g, _ in pairs if g in excluded))
        for key, method in METHODS.items():
            value = None
            if supported:
                # Saved taxon coefficients use six decimal places. Preserve them for every unmasked taxon.
                if len(kept) == len(pairs):
                    value = coefficients[key][t]
                elif key == "chain":
                    value = weight * coefficients[key][t]
                else:
                    value = math.fsum(w * groups[method, g] for g, w in kept)
            row["weighted_sppr_" + key] = value
        row.update({y: cr[y] for y in YEARS})
        support_rows.append(row)
    save_csv(output / "taxon_support.csv", support_rows)

    selected = [r for r in support_rows if r["common_support"]]
    assert selected
    values = []
    for y in YEARS:
        # A missing catch inside the fixed common cohort leaves a gap in all four curves.
        complete = all(finite(r[y]) for r in selected)
        covered = math.fsum(r[y] * r["retained_catch_fraction"] for r in selected) if complete else None
        total = math.fsum(r[y] for r in support_rows) if all(finite(r[y]) for r in support_rows) else None
        row = dict(year=y, npp_tc=den[y], total_lme_catch_t=total, common_catch_t=covered,
                   common_catch_pct=100 * covered / total if finite(covered) and total else None,
                   common_taxa=len(selected))
        for key in METHODS:
            tc = math.fsum(r[y] * r["weighted_sppr_" + key] for r in selected) / 9 if complete else None
            row[f"ppr_{key}_tc"] = tc
            row[f"ppr_{key}_npp_pct"] = 100 * tc / den[y] if finite(tc) and finite(den[y]) and den[y] > 0 else None
        values.append(row)
    save_csv(output / "pressure.csv", values)
    flags = manifest["effective_flags"]
    result = dict(unit=unit, model=model_id, period=central["model_years"], coverage=central["coverage_note"],
                  signed_review_date=central["researcher_review_date"], signed_geographic_fit=geographic_review["rows"],
                  reviewed_groups=signed["note"],
                  signed_exclusions=sorted(excluded), regional_overview_note=o["source_note"],
                  NPP_method=PRODUCT, NPP_units=den["units"], solver_runtime_policy=flags["runtime_policy"],
                  constructor=flags["constructor"], methods=method_info, checks_against_workbook=checks,
                  sources={p.relative_to(ROOT).as_posix(): h for p, h in hashes.items()})
    assert all(digest(p) == h for p, h in hashes.items())
    (output / "pressure_sources.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print(unit, len(selected), "of", len(support_rows), "taxa;", min(r["common_catch_pct"] for r in values),
          "to", max(r["common_catch_pct"] for r in values), "% of total catch")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("unit", nargs="*", metavar="LME_ID", help="Defaults to all three regions")
    args = parser.parse_args()
    if set(args.unit) - REGIONS.keys():
        parser.error("Choose from " + ", ".join(REGIONS))
    central_path = ROOT / "Project.xlsx"
    original = digest(central_path)
    central_book = read_book(central_path, sheets=["Models & coverage"])
    for selected_unit in args.unit or REGIONS:
        extract(selected_unit, central_book, original)
    assert original == digest(central_path)

