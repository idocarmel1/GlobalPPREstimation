# Designing a global PPR estimator

Discussion draft prepared 15 November 2026. This researcher-owned study package contains theoretical method proposals requested in chat, not executed experiments or adopted scientific results.

Open [the comparison and common framework](results/index.html), then any of the six separate HTML explanations:

1. [Taxon-level transport of existing group coefficients](results/method_01.html)
2. [A fitted partial correction using the observed contrasts](results/method_02.html)
3. [Fine–coarse comparisons and controlled aggregation](results/method_03.html)
4. [Constrained reconstruction of finer food webs](results/method_04.html)
5. [Analytical correction of aggregation effects](results/method_05.html)
6. [Bounds on unresolved PPR](results/method_06.html)

The researcher clarified the target: approach the accounting that would be possible with full within-group distributions of taxon/state efficiency and diet, including the associations lost when taxa are grouped. Predator–prey-specific efficiency data are explicitly outside scope. The observed grouped-chain → taxon-chain and grouped-chain → network-TE contrasts anchor the comparison of grouped and taxon-level accounting, with the fine-network result still unknown. The proposals therefore target hidden joint heterogeneity in TE, diet, effective output and catch under explicit accounting. Biological variation is distinct from uncertainty about unknown fine networks. This is attribution to observed catch, not a causal estimate of additional primary production induced by fishing. The proposals do not claim that aggregation always underestimates network PPR or that existing grouped data identify ecological truth.

Only researcher-validated parent model-region pairs are proposed as empirical inputs. Numerical eligibility, current source identity and signed-review restrictions must also be checked in a future authorized experiment. Artificial coarsenings and latent reconstructions are research variants, not newly researcher-validated models. The historical seven-pair cohort is described as dated evidence; this draft does not recertify its present eligibility.

No model solver or study analysis was run. Canonical models, existing study outputs, workbooks, signed reports and generated project views were not modified by this design work. The scripts here only typeset equations and assemble prose into HTML; they do not import or calculate with project scientific code.

`code/content/` contains editable method text, `code/build_pages.py` assembles the self-contained pages, and `evidence/reading_review.md` records source coverage and qualifications. All files can be read offline; external links are references only. Build with `python research/human/global_ppr_method_design_20261115/code/build_pages.py`.

The revised pages use shorter explanations, a shared G/T/N/U legend, and clearly introduced equations; Method 2 now includes a longer matrix derivation. LaTeX is rendered into embedded SVG with MathJax 3.2.2, so no browser scripts, fonts or internet connection are needed to display the mathematics. The rendered expressions are retained in `code/math_cache.json`. After editing an equation, refresh the cache with `node code/typeset_math.cjs <path-to-mathjax-full-3.2.2>` from this study folder, then rebuild. [MathJax documentation](https://docs.mathjax.org/en/v3.2/server/direct.html) describes the typesetting library. Temporary library files are not retained in the study.

The researcher’s hypothesis U/N < T/G is explicitly developed as a possible overlap between information recovered by network accounting and taxonomic refinement. Method 2 tests Û = N(T/G)^α, with 0 < α < 1 as a hypothesis when T/G > 1, while allowing the data to challenge that range. The full product N(T/G) remains a benchmark, not the default scientific estimate.

The methods are standalone estimation procedures, not stages of one estimator. Each uses eligible observations and its own assumptions, produces its own estimate or bounds, and declares coverage and extrapolation. No method requires another method's estimated result or fitted parameters. Method 3 now includes its own empirical ratio estimator. Shared inputs mean their errors need not be statistically independent. Compare estimates only after they are fixed; convergence supports a common range when precision and differing assumptions make agreement informative.

Method 2 includes the living-block matrix, pathway Jensen effect, matched fixed-10% network diagnostic K, and the conditional estimate U-hat = T(N/K). Its implied alpha is 1 − ln(K/G)/ln(T/G) where defined. The assumptions, conditional lower bound, TE–diet–catch limitations and near-unity ratio problem are explicit. These are proposed theoretical derivations, not new empirical results. No output of Method 3 or another estimator is needed for the central calculation.

Method 1 now includes a step-by-step mathematical explanation: log-scale slope, retention of each group’s actual network cost, taxon prediction, catch-weighted totals, mean-TL shift versus Jensen curvature, and the groupwise relation to T/G. A worked two-taxon example explains the arithmetic. Between-group fitting does not establish the within-group biological assumption; the page states this and the effective-output averaging limitation explicitly.

Method 3 now explains the aggregation equations, why preserved flows can still give different PPR, and a standalone empirical correction applied to target network estimates. Its current candidate table uses the 15 November 2026 registration screen (16 model-region pairs, 14 distinct model IDs), with eligibility restrictions and shared-parent dependence explicit. No scientific model or aggregation run was performed.
