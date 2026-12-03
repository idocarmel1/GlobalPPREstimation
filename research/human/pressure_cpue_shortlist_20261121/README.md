# Fishing pressure and catch rates in three marine ecosystems

Each figure pairs annual **primary production required by fisheries catch (PPR) as a percentage of regional net primary production (NPP)** with a stock- and fleet-specific commercial catch rate. Shaded years use assessment biomass or survey estimates. The axes share calendar years from 1998 to 2020, and all pressure series end in 2019. Vertical scales are linear and labeled separately for each region. The lower panels use the fisheries' original effort units.

| Region | Figure | Catch-rate observations | Sources and assessment windows |
| --- | --- | --- | --- |
| North Sea | [PNG](figures/north.png) · [SVG](figures/north.svg) | Commercial sandeel trawls, tonnes per 200-GT standard fishing day. Area 2r covers 1998–2019. Area 4 covers 1998–2005 and 2012–19. | [ICES figures, assessment tables and digitization](data/north/sources.md) |
| California Current | [PNG](figures/california.png) · [SVG](figures/california.svg) | Washington state-licensed sardine purse seiners, landed tonnes per reported set including unsuccessful sets. Observations in 2000 and 2004–13. | [Fleet reports, stock assessments and closure decisions](data/california/sources.md) |
| Patagonian Shelf | [PNG](figures/patagonia.png) · [SVG](figures/patagonia.svg) | Falklands commercial finfish trawls, standardized rock cod kg per fishing hour, 2005–15. The series ends five years before the survey trough. | [Government catch-rate figure, survey and assessment tables](data/patagonia/sources.md) |

[All plotted series in one CSV](plotted_data.csv). Each series has a row for every year on the axis. Empty value cells correspond to gaps. The source-file column points to the regional table. Each regional folder also includes the numerator and denominator for PPR/NPP, annual NPP provenance, per-taxon support, exact method flags, biomass evidence and inclusive shading dates.

The Patagonian Shelf [pre-episode comparison (PNG)](figures/patagonia_pre_event.png) and [vector figure (SVG)](figures/patagonia_pre_event.svg) show mean TE-based PPR/NPP in the three years before each reference year. Each episode's panel B rank gives the percentage of the 16 comparison windows with lower pressure under the same measure. TE-based PPR/NPP averaged 70.8% on this rank and common catch/NPP averaged 52.1%. The [plot script](code/plot_patagonia_pre_event.py) reads the deposited annual pressure and episode tables.

## What the panels show

In the North Sea the fixed-10% SPPR method gives the largest fishing footprint throughout the period and reaches 154.0% in 2019. The same catch and NPP yield 96.6% for the simple chain, 72.6% for proposed TE and 38.5% for proposed GE that year. Percentages above 100% are retained as calculated. The two sandeel areas have distinct catch-rate trajectories, and Area 4 has no published CPUE in the 2008–09 low-biomass window. [Annual pressure](data/north/pressure.csv) · [Stock and fleet data](data/north/cpue.csv)

In the California Current, Washington sardine catch per attempted set rose from 33.7 t in 2009 to 51.4 t in 2013. The verified fleet series ends before the 2014 sardine biomass crossing and the 2015 U.S. directed-fishery closure. NOAA’s 2020 benchmark provides fitted January spawning biomass for the sardine band. All 14 values in the catalogue’s sardine spawning-biomass field match the earlier assessment's rounded age-1+ biomass. The mackerel band ends in 2014 because its 2015–16 entries are forecasts. [Fleet data](data/california/cpue.csv) · [Biomass evidence](data/california/biomass.csv) · [Sardine source cross-check](data/california/sardine_catalogue_crosscheck.csv)

On the Patagonian Shelf, the Falklands rock cod survey recorded its peak in 2011 after a high 2010 baseline. By 2020 it was at 2.16% of the peak. Standardized trawl CPUE fell from roughly 418 kg/h in 2014 to 121 kg/h in 2015. The plot retains the later biomass window with the subsequent CPUE years blank. Hake and southern blue whiting have separate stock areas and their own assessment bands. [Fleet data](data/patagonia/cpue.csv) · [Survey and assessment biomass](data/patagonia/biomass.csv)

## Pressure calculation and coverage

All four methods use the project’s annual LME total catch in wet tonnes (landings plus discards), all basal sources and the saved `unidentified=method` treatment. For each LME, the comparison uses the intersection of catch taxa with finite coefficients for all four methods and positive allocations remaining after the **full signed display exclusions**. Excluded weights are dropped without redistribution. This includes signed mammal exclusions in California and the North Sea. The map's current default can include those mammals. The food web, source SPPR and denominator retain their original definitions.

1. For each method, multiply each included taxon's annual catch by its retained SPPR coefficient and sum the products. The simple chain uses the independent taxon lookup in **Classic PPR / Taxa**. The three model-based methods use the selected food web's saved coefficients. For an unmasked taxon the calculation uses the saved taxon coefficient with project rounding.
2. Divide the wet-weight PPR sum by nine to obtain tonnes of carbon. Divide by the same regional annual NPP in tonnes of carbon and multiply by 100. `pressure.csv` gives both carbon quantities alongside the resulting percentages.
3. The denominator is **NPP / NPP → ens_median_tC_yr** in each region workbook. The available ensemble changes from Antoine–Morel alone in 1998–2002 to five products from 2003 through 2019. The workbook retains the gap-filled Antoine–Morel baseline, regional mask and comparison-window provenance for each year. No NPP is extrapolated to 2020.

| Selected food web | Common taxa / catch taxa | Share of total regional catch across years | Geographic fit and diagnostic restrictions |
| --- | ---: | ---: | --- |
| ICES WGSAM 1991 North Sea | 312 / 384 | 93.55–100% | Approximately 87% of the LME, from the ICES IVa–c area proxy (86.53% direct overlap, 87.14% with a common land mask). Both proposed annual rows are `ok`. Both direct diagnostics are WARN, including sensitivity to expensive detritus. |
| CAL-2016 California Current, 2000–14 | 277 / 349 | 99.70–100% | Coastal domain estimated to cover 8–13% of the LME. Annual GE and TE remain provisional because of analogue/composition and source-stage assumptions. The signed diagnostics are WARN. The current transformed run grades both OK and records a TE detritus-recycling caveat. The signed mapping assigns 37.38% of reference 2019 landings with very low confidence. |
| PAT2024 Falkland Shelf, 2020 | 195 / 250 | 98.73–100% | Approximately 17.1% of the LME if the reported shelf area is almost entirely inside it. Annual GE and TE are provisional. Size/stage allocations and the unexplained separate-discard residual remain limitations. Both direct diagnostics are WARN. |

The common catch percentages describe tonnes represented by the coefficients. Geographic fit describes the area represented by the static food web. The annual pressure calculation applies that food web to regional catches throughout the period. The 2020 Falkland food web is thus applied retrospectively. Local fleet CPUE and whole-LME PPR/NPP can move differently because they cover different fisheries, species and areas. The figures support comparisons of timing within those limits.

The model IDs and hashes, signed-review source paths, model-specific group exclusions, constructor flags, full solver settings, diagnostics and selected workbook identities are in the three pressure source records. These are exploratory common-catch calculations using the user's provisional-display authorization. The signed reviews address the registered model extractions and reviewed configurations. [North Sea](data/north/pressure_sources.json) · [California Current](data/california/pressure_sources.json) · [Patagonian Shelf](data/patagonia/pressure_sources.json)

## Methods and flags

| Figure label | Stored method | Relevant settings |
| --- | --- | --- |
| Proposed GE | `new_GE` | `TE_option=GE`, `fix_EE_0_cases=True` |
| Proposed TE | `new_TE_EEfix` | `TE_option=TE`, `fix_EE_0_cases=True` |
| Simple trophic chain | `simple trophic chain` | Independent saved taxon SPPR from the project’s frozen trophic-level lookup, annual status `ok` |
| SPPR 1995 (TE = 0.1) | `SPPR_1995_TE0.1` | Model-group trophic levels with `global_TE=0.1`, `weights=consumption`, all-source annual status `ok` |

In all three retained direct calculations, `use_ge_floor=True` with `ge_floor=0.03` precedes `use_ee_floor=True` with `ee_floor=ee_threshold=0.1`. These runtime assumptions use a hypothetical external nonfishery mortality sink. The direct methods set `det_collapse_mode=never`, `det_open_mode=none`, `det_theta=1`, `det_external_sppr=0` and `DET_TE_vals=1`. The zero-EE solver flag is recorded separately from the runtime floor. The independent simple chain uses its own taxon lookup and has no Ecopath floor setting.

## Reproduction and checks

The deposited regional pressure files permit plotting without the original project workbooks. To rebuild the pressure files from the project, run from its root with Python 3.11+, openpyxl, NumPy and Matplotlib. The scripts read canonical project files and write only in this study.

```powershell
python research/human/pressure_cpue_shortlist_20261121/code/extract_pressure.py
python research/human/pressure_cpue_shortlist_20261121/code/plot.py
python research/human/pressure_cpue_shortlist_20261121/code/verify_figures.py
```

The extraction verifies each regional workbook against the selected model's retained manifest, the signed review hashes and the group coefficients in the execution record. Before narrowing the catch cohort, it reconstructs the saved annual PPR, covered catch and PPR/NPP for all 264 region–method–year combinations. The plotted percentages were independently reproduced from the workbooks to within 8.6 × 10⁻¹⁴ percentage points.

The final check reads the exported SVG coordinates against their labeled axis ticks. It compares all pressure vertices, observed CPUE values, gaps and band boundaries with the audit tables. It also checks each California catch/effort division and the North Sea and Falklands digitization calibrations. The PNG and SVG versions use the same plotting objects.

