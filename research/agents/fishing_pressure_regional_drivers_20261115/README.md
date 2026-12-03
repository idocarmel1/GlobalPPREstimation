# Regional drivers of the fishing-pressure figures

Read the [HTML investigation report](report.html). This supporting audit explains the frozen fishing-pressure v01/v02 results for North Sea (`LME_022`), California Current (`LME_003`) and Indonesian Sea (`LME_038`). It does not replace a model, extraction, reviewed calculation, selected model, signed review or figure.

## Findings

- North Sea: major caught fish groups have retained TE coefficients below the fixed-10% baseline. The 2015–2018 TE–baseline difference is −98.162 million t C/year; Mackerel and adult cod are the largest group reductions. Model/taxon TL differences also matter, but the simple chain remains above new_TE.
- California: Sharks contributes +174.779 million t C/year, 88.27% of the latest TE–baseline gap. Source shark–mammal feeding links and reciprocal feeding transmit very large coefficients into the pooled shark group. The four main mammal prey constitute 7% of shark diet and 72.77% of its TE coefficient equation. The Albacore group adds a low-EE and imported-diet/TL mechanism.
- Indonesia: adult large demersal predators contribute +133.923 million t C/year, 65.32% of the latest gap. Low EE and costly prey compound; a printed 0.1% mammal diet entry supplies 41.045% of this group's TE coefficient equation. Mixed guild definitions, fixed stage weights and broad analogues transfer this coefficient to regional catches.
- Display exclusions operate on catch allocations, not the upstream diet network. Conditional accounting with retained basal boundaries attributes 66.76% of California TE PPR and 22.94% of Indonesian TE PPR to feeding paths through the reviewed excluded groups. This is an isolated algebraic sensitivity, not a newly validated or rebalanced ecosystem.

## Reproduce

Run from the repository root with Python, `numpy`, `openpyxl`, `pypdfium2` and `matplotlib` installed:

```powershell
python research/agents/fishing_pressure_regional_drivers_20261115/code/analyze.py
python research/agents/fishing_pressure_regional_drivers_20261115/code/pathways.py
python research/agents/fishing_pressure_regional_drivers_20261115/code/source_checks.py
python research/agents/fishing_pressure_regional_drivers_20261115/code/build_report.py
node research/agents/fishing_pressure_regional_drivers_20261115/code/verify_report.js
python research/agents/fishing_pressure_regional_drivers_20261115/code/verify.py
```

The source figure package is the sibling `../Figures/fishing_pressure/v01/`. Its exact snapshot SHA-256 and expected results are retained in `inputs/`; the bounded three-region snapshot provides a fallback if that sibling package is unavailable. Current model-local workbooks, retained direct returns, the California author diet CSV and Buchary thesis remain required for source reconciliation. The analysis never invokes an Ecopath constructor, SPPR engine, selection/refresh command or publication routine. Workbook access is read-only.

The HTML works as a local file, including its 90 contribution-table choices. The report links to full CSVs and JSON evidence. Source-local links use the current repository layout. The SVG has editable text and shapes.

## Calculation and verification scope

- Total catch = landings plus discards; all basal sources; unidentified treatment `method`; default figure-era selections and signed group exclusions.
- Original mapping weights are retained. Excluded weights are dropped without redistribution. NPP is unchanged. The three model-based methods each have 100% included-catch support; simple-chain missingness is quantified separately.
- Contributions are mean annual catch × original group weight × coefficient difference / 9. Group and taxon decompositions reconcile to all 45 requested pair/period/region differences. The display's six-decimal taxon rounding residual is recorded separately from exact group sums.
- All 144 annual and 36 period values reproduce (maximum annual relative error about 1.57e−15). The 579 relevant group coefficients equal the current source-workbook cells. Six source matrices match their retained coefficients and their consumer equations.
- Current regional workbooks, coefficient workbooks, canonical models and signed reviews match the figure-era hashes. The complete current `interactive_map/trends.html` also matches the figure-era hash at investigation time.
- California: six decisive cells were independently checked in the original author diet CSV. Indonesia: three targeted Table 3.10 cells were visually checked on PDF page 81 / printed page 72. This is not a whole-paper re-extraction or whole-matrix source validation.

## Sensitivity boundaries

`paths_avoiding_excluded_consumers_fixed_basal` solves the retained linear feeding block with reviewed excluded consumer values clamped to zero and retained basal values held fixed. It is a conditional decomposition of feeding paths, including feedback. It does not normalize changed diets, re-estimate detritus costs, rebalance ecological flows or represent a feasible ecosystem without those consumers. Detritus may still encode their upstream accounting because its boundary is deliberately held fixed.

The supplemental `equal_0_1_efficiency_sppr_fixed_basal` calculation changes all consumer efficiencies to 0.1 while retaining diets and basal boundaries. It is not the classical baseline, which removes cycles before calculating TL. The North Sea sensitivity has spectral radius 1.447 and is recorded as unavailable, rather than publishing an inadmissible positive path sum. These sensitivities never replace the plotted values.

## Evidence roles and limitations

North Sea uses the reviewed deposited 1991 Rpath port with repaired loading, three detritus pools, explicit discard-return accounting and EE floor ON 0.1; it is not asserted equivalent to the accepted ICES native database. California uses its pinned completed author-equation runtime, GS and detritus/import conventions and floor ON 0.1. Indonesia uses current-input direct results from the archived pre-floor engine, runtime diet normalization and retained computational biomass-accumulation completions. Its historical “pending” prose predates the 14 November 2026 execution and signed review.

North Sea and California GE/TE retain WARN. California's published method status remains provisional. Indonesian GE is OK and TE is WARN. Signed review and successful arithmetic do not remove those restrictions or establish that pooled diets and fixed historical mappings are representative of all regional catch taxa. NPP cancels in within-period method ratios; temporal NPP proxies and ensemble changes still qualify changes in absolute pressure.

Supporting files are indexed in [the report](report.html#files). Original sources and calculations remain at their canonical model-local paths.
