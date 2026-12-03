# Source review for the theoretical design

Date: 15 November 2026. This record concerns reading and proposal development, not calculation or scientific approval.

## Project material

The review covered root README.md, all twelve files under explainers (including the current project contract and the unexecuted extraction-table recovery plan), and the current knowledge-graph scope. The canonical graph at tools/knowledge_graph/graph.json was queried as an index; source files were checked directly. Its scope is a 14 November snapshot and is not a model validation authority.

Relevant implementation inspected included PPRCalculator.py (efficiencies, network construction, SPPR_new, detritus accounting, diagnostics, classical methods and EE-floor behavior), ModelData/loading behavior through its code and guides, regional.py (catch allocation, coefficient inheritance, missingness and carbon conversion), trend_extras.js (the existing simple-chain-share global approximation), and the analysis/verification/cohort guards in the taxonomic-resolution studies.

## Retained studies

All README/report/process narratives were read in these four packages, with their analysis code and saved results inspected:

- ppr_taxonomic_resolution_20261016
- ppr_taxonomic_resolution_GE_20261016
- ppr_taxonomic_resolution_20261018_validated7
- ppr_taxonomic_resolution_GE_20261018_validated7

Additional context came from sppr_trophic_level_20261018_validated7, aggregated_transfer_efficiency_20261018 and te_mean_comparison_2026_09_11. Saved outputs were not regenerated. The older eight-model studies include the subsequently withdrawn Guinea 1998 pair; the seven-pair successors must not be conflated with them. Existing WARN/FAIL/provisional and review-specific conditions remain part of the evidence.

## External papers supplied by the researcher

The referenced 2020 source is a PDF file in the sibling background-material directory, rather than a directory:

- `../../../../../חומר רקע/שיטת חישוב 2020.pdf`: Luong, Dewulf and De Laender (2020), *Quantifying the primary biotic resource use by fisheries: A global assessment*, STOTEN 719, 137352. DOI https://doi.org/10.1016/j.scitotenv.2020.137352. Main paper and Supporting Information A (`נספח 2020.docx`) were read. Supporting Information B, the spreadsheet mentioned by the paper, was not found among the background-folder files inspected; the numerical fits were not independently reproduced.
- `../../../../../חומר רקע/שיטת חישוב 2015.pdf`: methods of the underlying network framework, DOI https://doi.org/10.1021/acs.est.5b02515.
- `../../../../../חומר רקע/מאמר 1995.pdf`: Pauly and Christensen (1995), including the Table 1 formula and Figure 2 efficiency distribution. Public author-hosted copy: https://www.seaaroundus.org/wp-content/uploads/2015/04/PrimaryProductionRequiredToSustainGlobalFisheries.pdf.

The 2020 bibliographic identity was also checked against https://biblio.ugent.be/publication/8663310. The paper's species/geometric-mean and within-species regressions have different targets; neither is a measured taxonomic-resolution correction to this project's TE method.

## Additional primary references

- Official EwE network-analysis documentation: https://pressbooks.bccampus.ca/ewemodel/chapter/network-analysis/.
- Pinnegar et al. (2005), *Aggregation and removal of weak-links in food-web models: system stability and recovery from disturbance*, Ecological Modelling 184, 229–248. Publisher abstract/search text reviewed: https://www.sciencedirect.com/science/article/abs/pii/S0304380004005496. Full article was not obtained in this review. Its aggregation findings motivate design controls; they do not establish a PPR bias direction.
- van Oevelen et al. (2010), *Quantifying Food Web Flows Using Linear Inverse Models*: https://link.springer.com/article/10.1007/s10021-009-9297-6. Supports feasible food-web flow ensembles; the proposed PPR extension is our design.
- Soetaert and van Oevelen (2009), *Modeling Food Web Interactions in Benthic Deep-Sea Ecosystems: A Practical Guide*: https://tos.org/oceanography/article/modeling-food-web-interactions-in-benthic-deep-sea-ecosystems-a-practical-g.

## Important interpretation checks

1. Jensen's inequality for a fixed exponential TL formula does not prove that every aggregated network underestimates PPR.
2. Taxon catch weights are distinct from the output weights implicit in a pooled network coefficient; unknown species outputs cannot be replaced with observed catches without an assumption.
3. `rho_living` describes the living requirement matrix, not a dynamical stability Jacobian. It does not alone determine footprint magnitude.
4. The EE floor creates a hypothetical external sink and does not commute with aggregation. Its effect must be isolated from resolution.
5. Current code qualifies older prose that TE always has zero detritus feedback: source-backed discard returns can generate a coupled TE detritus solve.
6. The `PP` output scope excludes detritus-labelled source columns; it is not automatically a full trace of locally originating new primary production.
7. Validation of a model, numerical eligibility of a particular calculation, and evidence for transferring an estimator globally are separate.
8. Global extrapolation requires nonoverlapping geographic support and an explicit transfer model; historical regional sums are not a world total.

The six HTMLs state proposals, their mathematical domains and falsifiable tests. None of their new methods has been fitted or tested on the models in this task.

## Researcher clarifications incorporated

The target is full-distribution accounting concealed by group aggregation. The feasible scope is TE distributions within groups; predator–prey-specific TE data are not required. The design uses both observed contrasts: G = grouped SPPR_1995_TE0.1 PPR, T = taxon simple-chain PPR, and N = grouped SPPR_new_TE PPR. The missing resolved-network cell U is represented as U = G(T/G)(N/G)κ on common support. The benchmark κ=1 is explicitly testable; the observed three cells alone do not identify κ. Groupwise summation and mean-TL versus centered Jensen components remain explicit.


## Method 2 expansion and independent estimation design

The researcher requested standalone estimates, compared only after calculation. This supersedes earlier suggestions to use Method 3 as a required calibration stage for Methods 1 and 2. Each proposal now states its own output and assumptions. Shared inputs and accounting can still produce correlated errors; convergence is supporting evidence rather than proof.

Method 2 adds the living-block matrix derivation, matched fixed-10% network diagnostic K, conditional estimate T(N/K), implied alpha and conditional lower-bound interpretation. The transfer assumptions are explicit and are not empirical findings. The source formulation and the effective-output aggregation identity were checked against the project explainer and the October 16 taxonomic study. No model calculation was performed. The only numerical illustration uses arbitrary ratios 2 and 1.5. HTML checks covered seven pages, 105 local links and 45 rendered math instances; eight Method 2 equation graphics were visually inspected. Full page layout was not browser-inspected.


## Method 1 mathematical expansion

Expanded the Method 1 HTML from the October 16 study’s anchored taxon-cost derivation, exact mean-shift/Jensen decomposition, network-PPR weighting and aggregation limitations. Added a step-by-step log-regression derivation and a two-taxon illustrative calculation; no historical empirical cohort total was promoted to a current result. The between-group slope and within-group transport assumption are explicitly separate. Groupwise b=1 equivalence is not asserted for regional T/G, and b is distinguished from alpha. The illustration was checked numerically; all eleven Method 1 equations were visually inspected as rasterized SVGs. All seven pages passed 105 local-link and 49 math-instance checks. The other six HTML files were unchanged by SHA-256. No scientific models were run or modified.


## Method 3 mathematical expansion and candidate screen

Expanded the controlled-aggregation proposal with flow-sum formulas, consumption-weighted TE and diet fractions, retained internal predation, matched catch, source accounting, and an independent empirical ratio estimator. The transfer from finite-resolution parents toward unknown finer accounting is explicit and conditional. No model was aggregated or executed.

Read the current Project.xlsx Models & coverage registration and canonical group names/counts using canonical discovery. The snapshot records 16 registered validated pairs and 14 distinct model IDs; all compared registered model and report hashes matched, and the Project.xlsx hash was unchanged at page verification. This is a candidate screen, not a diagnostic or full signed-review applicability audit. Read model notes for structural priorities and retained restrictions, including TE failures in Humboldt and ETP, WARN/eligibility limits in California, finite port identity in North Sea, the revised successful Visayan configuration, and repeated Western Pacific regional applications. Details and exact source hashes are in method_03_candidates.json.

Checked the invented arithmetic examples (pooled TE 0.175; pooled prey fraction 0.375; corrected PPR 250). Verified 116 local links and 56 math instances across seven pages. Twelve Method 3 equation graphics were visually inspected. The other six HTML pages were unchanged by hash. Full browser-page layout was not inspected.
