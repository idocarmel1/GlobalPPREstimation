# Method 1: anchored taxon-TL cost transport, TE and GE

Researcher-owned study requested 15 November 2026. [Open the results](results/index.html) and [mathematics with worked intuition](results/explanation.html). The [broader design study](../global_ppr_method_design_20261115/results/index.html) and prior October studies are unchanged.

**Updated calibration following the user's clarification:** use all 16 validated applications to estimate factors, retaining diagnostic flags as annotations rather than excluding parents. The main TE/GE fits now use **14 ecological parents and 469 review-included consumer groups** each; Western Pacific contributes one parent. TE b = 1.250626 and GE b = 0.953150. The [all-validated annual factor table](results/all_validated_annual_factors.csv) includes all 16 regions, original flags and per-region research sums. This does not change saved numerical approval. The earlier narrower analyses below remain explicitly labeled sensitivity comparisons.

All **16 registered, selected researcher-validated model-region pairs** (14 ecological parents) are captured and audited. Registered validation is not numerical eligibility. Five pairs have saved annual status `ok` for both accounting methods. A separately labeled conditional population admits additional retained provisional results without explicit failure/budget restrictions: 11 TE and 12 GE pairs. No full-16 numerical total is claimed. Restricted Humboldt, Western Pacific, and ETP TE cases retain exact gaps and source wording.

TE and GE are fitted separately with ecological-parent intercepts. Primary fitting gives equal total weight to each parent and uses its review-included consumer groups. The actual group SPPR anchors each taxon's cost, retaining the group residual. No other proposed method sets the slope or calibrates the result. Original catch shares, exclusions and coefficient restrictions are preserved.

Annual estimates span **1950–2019**, using total catch (landings plus discards), fixed coefficients, and the project division by nine to convert to tonnes of carbon. Baselines are each accounting method's uncorrected network coefficient, standard `new_TE_EEfix`, taxon simple trophic chain, and grouped `SPPR_1995_TE0.1`. Matching-support and native uncorrected baselines are distinct columns. Missingness is not replaced with zero. Complete-support flags refer to review-included mapped allocations, not all regional catch.

Combined results deliberately use a conservative, geometry-screened LME subset. HS/EEZ units and positive-area-overlapping LME combinations are not summed. All regional outputs remain available independently. The exact rule, retained units and intersections are in [combined_domain.json](inputs/combined_domain.json). Conditional combined curves cover eight pairs; eligible curves cover five. These are regional-domain estimates, not global extrapolations.

## Reproduce

Python 3.11+, numpy, matplotlib and shapely are required. Source workbook reads use the repository's existing XML reader. No calculator is constructed, and no canonical scientific file is written.

From the repository root:

```powershell
python research/human/method1_taxon_transport_20261115/code/geography.py
python research/human/method1_taxon_transport_20261115/code/analyze.py
python research/human/method1_taxon_transport_20261115/code/verify.py
python research/human/method1_taxon_transport_20261115/code/all_registered.py
python research/human/method1_taxon_transport_20261115/code/render.py
python research/human/method1_taxon_transport_20261115/code/verify.py
```

`analyze.py` uses the retained study inputs; `verify.py` checks their original sources have not changed, independently solves weighted design matrices, independently reconstructs all annual taxon sums, tests exact decompositions and b=1 group identities, and checks report links. The first verification also writes the sensitivity table read by the report. The final verification checks delivered navigation. Seed 20261115 fixes 1,000 whole-parent bootstrap draws. Bootstrap intervals describe calibration variability conditional on fixed coefficients, catch, mapping and transport assumptions; structural scenarios are not confidence bounds for true PPR.

The recorded runtime for this execution is `C:/Users/idoca/AppData/Local/Programs/Python/Python311/python.exe`; the Windows `python` alias was unavailable in this session.

`code/capture.py` was run to create the frozen input package from current canonical discovery, Project.xlsx, selected regional workbooks and model-local manifests/snapshots. It checks source/model/report/snapshot hashes, selected/results identities, manifest-bound configuration evidence, and current/snapshot coefficients. **Do not recapture merely to reproduce:** that replaces the frozen inputs. A changed source requires deliberate successor/version review.

The adapted explanation's editable source is `code/explanation.json`; its frozen SVG equation cache is `inputs/equation_cache.json`, copied from the Method 1 design explanation. Source hashes are recorded in `evidence/explanation_sources.json`. HTML and equations work offline; each scientific figure has standalone PNG and SVG exports.

## Evidence and machine-readable outputs

- [Pair/method coverage](results/coverage.csv), [regression observations](results/group_records.json), and [fits with leave-one-parent-out results](results/fits.json).
- [Regional annual estimates](results/annual_regions.csv), [non-overlapping combined estimates](results/annual_LME_totals.csv), and [annual calibration intervals](results/annual_calibration_intervals.csv).
- [Exact group/year mean-shift and Jensen decomposition](results/annual_decomposition.csv), [weighting/calibration slopes](results/calibration_sensitivity.csv), and [structural sensitivity totals](results/sensitivity_totals.csv).
- [Source ledger](inputs/source_hashes.json), [frozen complete cohort/configuration/catch evidence](inputs/cohort_data.json), [capture checks](evidence/capture_verification.json), and [independent verification](evidence/independent_verification.json).

This study measures associations between model groups and transports them within groups under an explicit assumption. It does not reconstruct taxon diets, prove fine-web balance or identify true PPR. Signed reviews, scientific inputs, prior studies and shared maps/workbooks are preserved.
