# Sensitivity of regional PPR to a minimum gross growth efficiency

This experiment covers 15 distinct researcher-validated Ecopath food webs and 17 regional applications. It includes both North Sea models. Papua New Guinea, Kiribati (Gilbert Islands) and the western central Pacific share one Warm Pool food web and each has its own catch weights. The cohort comes from signed model-local verdicts dated through 14 November 2026. Current model selection is independent of inclusion.

![GE and TE sensitivity to a minimum gross growth efficiency](results/ge_floor_sensitivity.png)

[Zoom in on changes within 10% of baseline](results/ge_floor_sensitivity_detail.png).

At 0.1%, every regional change was under 1%. At 1%, California Current PPR fell 45.9% under GE and 54.4% under TE. At 5%, the median changes across the 17 applications were −0.85% for GE and 0% for TE. Eight GE and five TE applications fell by at least 1%. The 5% threshold affected 79 groups across 13 food webs. Bay of Bengal and Warm Pool had no eligible groups below the highest floor.

| Regional application | GE change at 5% | TE change at 5% |
|---|---:|---:|
| California Current | −64.77% | −75.79% |
| Kuroshio Current · Watari | −17.47% | −18.74% |
| Indonesian Sea · Java Sea | −5.27% | −22.53% |
| Patagonian Shelf · Falkland | −0.85% | −18.04% |
| North Sea · ICES | −8.09% | 0.00% |
| North Sea · Scotland | −1.85% | 0.00% |

All 30 GE and TE baselines reproduced their retained group coefficients, with a maximum scaled difference below 6 × 10⁻¹⁶. All 17 applications had compatible catch mappings. Across the 765 model scenarios, no scenario produced nonfinite flows or coefficients, or negative consumer respiration. Arabian Sea and Warm Pool retained their baseline strict mass-balance residuals. Humboldt's GE result is shown for the reviewed pooled configuration. The pooled recycling gain fell from 0.728 at baseline to 0.708 at 5%, while the unpooled gain remained above one throughout. The 31 intermediate negative-source flags identified by the accelerated numerical solve in Arabian Sea and Visayan Sea cleared on native rerun and remain documented in the diagnostics.

## Scenario

For each threshold from 0.1% to 5.0% in 0.1-percentage-point steps, each living consumer with finite production and positive finite biomass and consumption receives a floor on its effective baseline gross growth efficiency. The 0% row is the untouched baseline. Producers, detritus, imports and groups with zero consumption have no consumer GE intervention.

```text
P₁ = max(P₀, floor × Q₀)
ΔP = P₁ − P₀
BA₁ = BA₀ + ΔP
PB₁ = P₁ / B₀
EE₁ = 1 − M₀ / P₁
R₁ = Q₀ − egestion₀ − P₁
```

The experiment represents more production from the same food intake and directs the difference into biomass accumulation. Biomass and consumption are held fixed for this accounting comparison. Diets, catch, predation, migration, egestion, mortality, discard returns and detritus routing are held at their effective baseline values. The production check includes any separate external mortality export already in the reviewed runtime. The engine derives TE from `(P − M₀)/Q` for consumers with positive production. Thus `GE` and `TE` can both rise even when baseline mortality stays fixed. The study applies each change to the completed model state without another round of loading, EE floor transformation, or balancing.

Before interpreting a curve, the study compares freshly solved zero-intervention group coefficients with the retained values for all sources, internal sources and primary producers. The Scotland model starts from the 14 November corrected runtime. It incorporates the reviewed seabird self-feeding removal and 13 loader-derived BA updates, with EE floor OFF. The ICES North Sea model retains separate detritus pools and explicit discard-return accounting. Java Sea retains its archived pre-floor loader and normalized diet/BA completion. Watari retains its explicitly routed seabird export. For the four migrated models without a formal replay descriptor the study loads their hash-bound post-migration states. It restores two exact archived loader dependencies by recorded SHA-256. For Bay of Bengal, the replay uses the original direct-method engine. An AST comparison showed that the archived run's optional derivative changes only the unused EwE path method.

GE uses `new_GE` and TE uses `new_TE_EEfix`, with each model's archived settings. Where a fixed-source linear solve reproduced both full native coefficient matrices and their convergence checks at the unchanged baseline and 5% endpoint, the sweep uses that solve for the feeding block. The ICES calculation solves each basal-source column on its reachable groups, preserving exact mathematical zeros for disconnected groups. Detrital scaling and diagnostics still run in the pinned engine. Accelerated failures were checked with the native solver, except for the known unpooled Humboldt diagnostic. The model files record the solver and any initial accelerated flags. Each threshold has an explicit diagnostic status. Humboldt's reviewed GE configuration uses automatic detritus pooling. The reported engine grade still carries the unpooled divergence test when the actual returned pooled solution converges. The signed review also records an unexplained negative benthic detritus stock residual for Humboldt.

## Regional weighting

For each application, regional PPR is the group SPPR multiplied by the group's allocated 2015–2018 mean total catch, summed across included groups and divided by nine to express t C per year. Total catch includes landings and discards. All basal sources are included, including imports under the original model conventions. The calculation uses the model's saved assignments for unidentified catch, exact group weights, and signed display exclusions. Omitted shares retain their original allocations. Excluded groups remain in the internal food web, so feeding paths through them can still affect coefficients of caught groups. The CSV uses full-precision group coefficients before weighting. Figure-era display rounding is outside this arithmetic.

The study acquired cohort evidence without following the active selection. It checked the figure snapshot against the live workbooks' recorded bytes where exact. For Scotland it checked the 2015–2018 catch slice and the exact-model matching table against the figure snapshot, and took the exclusion names from the signed corrected review. The frozen cohort records source identities, annual catch, per-taxon weights, per-group mean tonnes, exclusions, runtime references, and the retained direct coefficients used for the audit. The main graph divides each application by its own GE or TE baseline. Absolute PPR remains available by application.

## Results and reproducibility

- [Regional PPR](results/regional_ppr.csv) gives absolute and percentage results for both methods, with catch coverage and comparison issues.
- [Model diagnostics](results/model_diagnostics.csv) gives intervention counts, incremental BA in each model's native flow units, biological balances, convergence, SPPR balance and warning/failure details.
- [Group coefficients](results/group_coefficients.csv.gz) gives the all-source, internal and primary-producer coefficients for every group, method and threshold.
- [Regional catch weights](results/regional_catch_weights.csv) gives mean group catch and display exclusions.
- [Frozen cohort and input hashes](inputs/cohort.json.gz) includes the signed cohort, catch and matching snapshot, plus exact retained baseline references. The numbered `results/model_*.json.gz` files include baseline group state, affected-group state at every threshold, and method-level diagnostics and coefficients.
- [Summary and baseline audits](results/summary.json) and [verification](results/verification.json) record the numerical checks.

Run from the project root in the project Python environment with NumPy, pandas, SciPy, SymPy, igraph, tqdm, openpyxl and matplotlib.

```powershell
python research/human/ge_floor_sensitivity_20261119/code/run_sweep.py
python research/human/ge_floor_sensitivity_20261119/code/report.py
python research/human/ge_floor_sensitivity_20261119/code/verify.py
```

[Freeze the inputs](code/freeze_inputs.py) to reacquire source evidence from the repository and the sibling `../Figures/fishing_pressure/v01/` snapshot. Reproduction from the retained study cohort needs the hash-bound canonical model and archived runtime/engine sources. The simulation, summaries and figure write inside this study directory.
