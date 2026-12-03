# Regional PPR under the new GE-first and EE-second defaults

**California Current** PPR/NPP went from **10.67% to 4.32% under GE** and from **60.13% to 17.04% under TE**. For the **Indonesian Sea’s Java Sea model**, PPR/NPP went from **3.44% to 3.31% under GE** and from **35.81% to 27.55% under TE**. Both group selections give the same values for these models because their HTML-excluded groups carry zero mapped catch in 2015–2018. The [full PPR/NPP table](results/ppr_npp_table.md) shows the retained and new values for all applications.

The Eastern Tropical Pacific is the main case where the group selection matters. With all groups, GE and TE PPR decrease by 28.15% and 58.20%. With the HTML-included groups, the decreases are 2.16% and 7.62%. The HTML excludes roughly 54,472 tonnes per year of mapped catch there. Humboldt is the only other application with positive catch in excluded groups. Its percentage change is the same to two decimals under both selections, although absolute PPR differs.

![GE and TE changes for both catch group selections](results/regional_ppr_change.png)

| Regional application | All groups GE | All groups TE | HTML-included GE | HTML-included TE |
|---|---:|---:|---:|---:|
| **California Current** | **−59.52%** | **−71.67%** | **−59.52%** | **−71.67%** |
| Humboldt Current | −6.34%† | 0.00% | −6.34%† | 0.00% |
| Patagonian Shelf · Falkland model | −0.40% | −13.80% | −0.40% | −13.80% |
| North Sea · ICES | −7.71% | 0.00% | −7.71% | 0.00% |
| North Sea · Scotland | −1.77% | 0.00% | −1.77% | 0.00% |
| Arabian Sea | −0.07% | 0.00% | −0.07% | 0.00% |
| Bay of Bengal | 0.00% | 0.00% | 0.00% | 0.00% |
| Gulf of Thailand | −1.26% | 0.00% | −1.26% | 0.00% |
| South China Sea | −0.10% | −0.81% | −0.10% | −0.81% |
| Sulu-Celebes Sea | +0.01% | −0.02% | +0.01% | −0.02% |
| **Indonesian Sea · Java Sea model** | **−3.86%** | **−23.08%** | **−3.86%** | **−23.08%** |
| East China Sea | −0.06% | 0.00% | −0.06% | 0.00% |
| Kuroshio Current · Watari model | −2.48% | −2.54% | −2.48% | −2.54% |
| Papua New Guinea · Warm Pool | 0.00% | 0.00% | 0.00% | 0.00% |
| Kiribati (Gilbert Islands) · Warm Pool | 0.00% | 0.00% | 0.00% | 0.00% |
| Western Central Pacific · Warm Pool | 0.00% | 0.00% | 0.00% | 0.00% |
| Eastern Tropical Pacific | −28.15% | −58.20% | −2.16% | −7.62% |

† Humboldt GE uses the reviewed automatic detritus pooling configuration. Its pooled recycling gain is 0.709 and the relative PPR budget gap is about 3 × 10⁻⁸. The native diagnostic still reports FAIL for the unpooled recycling test, whose gain is 1.552, and records an unexplained negative detritus stock residual. Arabian Sea and Warm Pool retain strict model-balance failures and their native method warnings. The CSVs retain the diagnostic grades and the model files retain the full returns.

## Calculation

The [original sensitivity study](../ge_floor_sensitivity_20261119/README.md) supplies the 15 food webs, 17 applications, completed audited runtimes, retained GE and TE coefficients, model-specific solver options and 2015–2018 catch mappings. The current calculator reproduced all 30 retained GE and TE coefficient sets on those exact retained runtimes. The maximum scaled difference across group coefficients and source scopes was 5.59 × 10⁻¹⁶.

The new run applies the 3% GE floor and then the strict 0.1 EE cutoff to the same completed pre-floor states. GE increased production in 68 groups. The subsequent EE step redirected mortality in 27 groups. The two contributions enter the same external nonfishery sink. Each comparison is against the retained configuration for that exact model. The Java Sea and corrected Scotland baselines had EE flooring off, and the Visayan Sea baseline had a 1.0 EE replacement for groups below its 0.1 selection cutoff.

Each native solve uses the whole food web and all basal sources, including imports where present. The all-groups calculation sums every group’s assigned catch times its SPPR. The second calculation applies the default included-group mask from the [map HTML](../../../interactive_map/index.html) and [trends HTML](../../../interactive_map/trends.html) to both the baseline and new totals. The two pages agree for all 17 exact applications and match the original study’s masks. Excluded catch shares are omitted at aggregation and keep their original allocation. Mean landings plus discards for 2015–2018 supply the weights, and the sum is divided by nine for tonnes C per year.

PPR/NPP divides each mean PPR by the same mean regional NPP in the parent fishing-pressure figure for 2015–2018. The ratio uses all four NPP years for every application. Both North Sea models use the same North Sea denominator. The [frozen NPP inputs](inputs/figure_npp.json) record the exact values and the parent figure HTML hash.

## Files and reproduction

- [All-groups comparison](results/regional_ppr_all_groups.csv) and [HTML-included comparison](results/regional_ppr_html_included_groups.csv) give baseline and new PPR in tonnes C/year, NPP, PPR/NPP, changes in percentage points and relative changes, and diagnostic grades.
- [Group weights and HTML inclusion](results/group_inclusion.csv) lists the exact group membership and mapped mean catch. [Summary](results/summary.json) records the model counts, HTML hashes and statistical ranges.
- [Evidence index](evidence/index.json) links the lossless runtime states, full native diagnostic returns and group-by-source matrices for each model. [Completeness check](evidence/completeness.json) records the verification.

From the project root, use the Python environment with NumPy, pandas, SymPy, SciPy, igraph, tqdm and matplotlib.

```powershell
python research/human/ge_ee_default_comparison_20261119/code/run_comparison.py
python research/human/ge_ee_default_comparison_20261119/code/report_comparison.py
python research/human/ge_ee_default_comparison_20261119/code/verify_comparison.py
```
