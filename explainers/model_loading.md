# Extracted model values versus the calculation model

`model.json` should represent the extracted model values, with missing values and any accepted corrections or transformations traceable to their evidence. It is not automatically the exact model used in calculations: a selected JSON can already be an accepted transformed variant, and loading changes the in-memory representation further. Each distinct variant owns its single canonical model.json and adjacent model_notes.md under the [project layout](structure.md); no redundant source-model or computational-input JSON accompanies it. The regional selection, input hash, executed code and recorded settings establish which version produced a result. The [project guide](../README.md) and [direct-diagnostics contract](../tools/skills/paper-to-ppr/references/direct-diagnostics.md) require candidate-specific settings; the defaults below are not a universal regional configuration.

The forward sequence is **selected input → parsed groups and flows → deterministic completion → optional LIM → completed audited state → optional GE floor → optional EE floor → SPPR**. Inspect source, completed pre-floor and effective runtime values separately.

## Default settings: what they mean

The [exporter's `load_model()`](../tools/scientific_code/PPREstimation/create_PPRS_excel.py) calls `PPRCalculator.from_modeldata()` with the following effective settings. These differ from calling the [bare calculator](../tools/scientific_code/PPREstimation/PPRCalculator.py) directly.

| Setting | Exporter | Bare constructor / `from_modeldata()` | Meaning and rationale |
|---|---|---|---|
| `underdetermined` | `True` | `False` | After deterministic completion, allow optimization of remaining missing flows. This makes incomplete inputs calculable, subject to the limitations below. |
| `zero_catch` | `True` | `True` | Missing catch becomes zero, an assumption consistent with unfished groups but not evidence that an unknown catch was zero. |
| `zero_biomass_accum` | `False` | `True` | The exporter leaves missing living-group accumulation available for equation solving; the bare API assumes zero accumulation, corresponding to steady state. |
| `default_gs` | `True` | `True` | Supply a missing unassimilated-food fraction: normally 0.2 for consumers, with the small-zooplankton exception below. |
| `weight_flow`, `weight_guess` | `1`, `1` | `1`, `1` | Weight scaled minimum-flow and deviation-from-initial-guess penalties in LIM. Equal weights do not make the guesses observations. |
| `normalize_DC` | `True` | `False` in `from_modeldata()` | Divide every nonzero diet row by its sum, including imported food. This enforces relative diet fractions but changes reported fractions. The bare constructor defaults to normalize_DC=False and passes an explicit request through; it does not normalize unless requested. |
| `DC_tol` | `0.001` | `0.001` in `from_modeldata()` | Allow 0.001 absolute consumer-row deviation before a warning under normalization, or rejection without it. The code documents rounding as the rationale; a material deficit still needs source review. |
| `balance_BA_after_DC_normalization` | `True` | `True` | For an eligible living group whose raw production identity is already consistent and whose counterfactual terms are finite, offset normalization-induced predation by the negative delta in runtime biomass accumulation. Other groups retain their original runtime BA and a reason in the transformation ledger. Input ModelData/JSON remains unchanged; this is computational closure, not observed BA. |
| `use_ee_floor`, `ee_floor` | `True`, `0.1` | `True`, `0.1` | Apply the runtime EE floor to eligible groups whose effective EE stays below the threshold after the GE step. |
| `use_ge_floor`, `ge_floor` | `True`, `0.03` | `True`, `0.03` | Apply the runtime GE floor to eligible consumers before testing the EE cutoff. Use `use_ge_floor=False` or the standalone exporter's `--no-ge-floor` to opt out. |

Floor values accept finite numbers in `[0, 1]`, excluding Booleans. The GE default applies to fresh construction, including fresh seed dictionaries. Completed historical states and audited configurations without a recorded GE setting keep GE flooring off.

With normalization enabled, even rows within tolerance are rescaled. An empty consumer row stays zero after normalization; this operation cannot reconstruct missing prey.

## Deterministic completion and other transformations

[ModelData](../tools/scientific_code/PPREstimation/ModelData.py) converts numeric strings and missing sentinels, classifies `pp=0/1/2` as consumer/primary producer/detritus, renames `export` to `catch`, and derives production `p=B×PB`, consumption `q=B×QB`, other mortality `M0=p×(1−EE)` and net migration `emigration−immigration`. The JSON parser recomputes other mortality from PB and EE rather than retaining an independent `other_mort` estimate.

The calculator then:

- Fills missing biomass with **1**, a numerical placeholder that does not recover biological biomass. Since flows were derived earlier, this also does not reconstruct missing production or consumption from the original rates.
- Defaults missing immigration, emigration, net migration and detritus import to zero. Runtime net migration subtracts detritus import to represent an external inflow.
- Sets nonconsumer respiration/egestion to zero and detritus/import other mortality to zero; sets detritus/import EE to 1 during deterministic completion. Detritus catch is set to zero by the JSON loader.
- Fills missing consumer GS with 0.2. Names matching a hard-coded multilingual small-zooplankton whitelist, after removing spaces, underscores and hyphens, receive 0.4. This is name matching, not taxonomic inference; existing GS values are retained at this step.
- Derives egestion `q×GS`, recomputes predation from diet-weighted consumption, and solves an equation when exactly one term is missing: `q=p+respiration+egestion` or `p=M0+catch+predation+net_migration+biomass_accum`. It recomputes efficiency ratios and rates from flows.

A synthetic `diet_import` source is added to the group table and diet matrix. Absent prey pairs are structural zeros; explicitly unknown consumer prey or imported-diet fractions remain unknown and fail calculation validation. Missing imported-diet cells for nonfeeding PP/DET/Import roles receive a recorded operational zero without changing the source JSON. Supplied nonzero values are retained.

Detritus routing uses group-to-pool fractions independently of feeding. Canonical `detritus_fate_by_pool` cells take precedence over embedded diet-fate cells, including explicit zero. `_finalize_det_fate()` preserves supplied producer and detritus routing rather than replacing detritus rows with self-identities. Legacy defaults apply only to genuinely absent routing; explicitly unknown pool fractions cannot validate. Partial routing remains as supplied, with its unrouted remainder included in the formulation-specific export budget. Known detritus accumulation is preserved before the EE floor; the separately reported `detritus_stock_residual` records what the loaded flows imply instead of presenting a closure residual as a source observation.

Explicit fishery discard returns are internal transfers, separate from natural mortality/egestion routing. The supported Rpath companion adapter joins donor `discards_by_fleet` to exact fleet rows and detritus columns in `published_companions/Rpath_parameter_model.csv`. It does not guess absent fleet or pool identities. `discard_returns` records absolute donor-to-pool flows, while metadata identifies complete, unavailable or incomplete routing. Positive discards with incomplete routing cannot silently become zero returns. Source catch remains unchanged; returned material enters detritus once, and only the returned share is removed from external catch in the SPPR balance. Fishery PPR continues to use the source catch vector.

Published TL values and their missing markers are retained by the JSON parser. Missing runtime TLs can be calculated from the loaded diet via `(I−DC)⁻¹·1`, without cycle removal at initialization; this does not turn a derived TL into a source observation. LME/country metadata come from supplied identity or the canonical regional path, not a fixed LME default.

## LIM and balancing: useful completion, limited assurance

`apply_lim()` optimizes **per group**, only missing `q`, `p`, respiration, egestion, `M0` and accumulation. It keeps known flows fixed, conditionally imposes the two balance equations, and conditionally bounds EE to 0–0.95 and GS to 0.10–0.35. Accumulation can be negative. Predation and diets are fixed during optimization. Afterwards, predation is recomputed from final consumer consumption, followed by routed detritus inflows, exports and accumulation, and then efficiency ratios and PB/QB. The group table and runtime vectors therefore reflect the post-LIM flows. This refresh can reveal living-group production residuals; it does not rebalance known biological flows or perform a coupled reconstruction of the food web.

During LIM finalization, EE values with `abs(EE) < 1e-10` become exactly zero by setting runtime `M0 = P` before recomputing detritus flows. Values outside that cutoff and missing values remain unchanged by this precision correction; the input JSON is preserved.

On optimizer failure, the implementation prints a message and leaves unsolved cells missing; it does not write the initial guesses back. Runtime construction subsequently fills most missing flow vectors with zero and missing EE/GE with one. These fallback values require explicit review.

Construction checks balance and creates a separate `balanced_model` copy. Its default adjustment absorbs residuals into growth and net migration while preserving production. The exporter returns the original completed calculator; SPPR uses that object's state unless a caller explicitly substitutes the copy.

## EE floor: a calculation assumption

After the GE step, the default EE floor raises valid effective EE strictly below 0.1 for eligible real living consumers and primary producers with positive production. Detritus, synthetic/import groups, operational nonfeeding groups and invalid/missing inputs are excluded; unknown or invalid source EE stays excluded even when the loader supplied a runtime value. It sets `M0_effective = P × (1 − EE_effective)` and adds `M0_before_floor − M0_effective` to the external nonfishery sink. This hypothetical nonfishery export preserves living biomass, production, consumption, diets, predation, catch, respiration, egestion, living accumulation and migration. Fishery PPR still uses catch alone.

Reduced mortality plus unchanged egestion follow the existing detritus fate fractions; the removed mortality leaves through the new sink once. Detritus inflows, stock residuals and unrouted export are refreshed. A negative stock residual remains an explicit limitation rather than becoming an invented source. Production and SPPR budget checks include the external sink separately from detritus export. Compare `source_EE`/`source_M0`, `EE_before_floor`/`M0_before_floor` and effective values in the saved ledger.

The [shared EE-floor contract](../tools/skills/paper-to-ppr/references/ee-floor.md) describes migration and provenance. An explicit `calculation_engine_upgrade='ee_floor_v1'` keeps archived loader bytes as the audited base and runs current accounting after initialization, recording both code hashes. Missing historical flags do not establish ON; unsupported pinned ON configurations reject. Original signed diagnostics remain historical review evidence, and new diagnostics have their own eligibility.

## GE floor

The GE floor acts across the completed food web before EE eligibility is evaluated. It applies to living consumers with finite production and finite positive biomass and consumption, including eligible mammals. Producers, detritus and imports keep their completed values during the GE step.

When `P < 0.03 × Q`, the default sets `P_new = 0.03 × Q`, `PB_new = P_new / B`, and `R_new = Q − egestion − P_new`. It derives effective EE as `1 − M0_effective / P_new`. The increase `P_new − P_old` goes to the shared external nonfishery sink. The GE step holds biomass, consumption, diets, catch, predation, migration, egestion, biomass accumulation, internal mortality and detritus flows fixed. A consumer starting at 1% GE and 0.02 EE reaches about 0.673 EE at 3% GE and is above the default EE cutoff.

`external_mortality_export` is the combined flow used once in the production and SPPR budgets. `ee_floor_ledger` records the EE step and `ge_floor_export` records the separate GE contribution by group. Standalone workbook exports include the per-group GE contribution. The [sensitivity study](../research/human/ge_floor_sensitivity_20261119/README.md) analyzed its own historical scenario, which allocated the additional production to biomass accumulation.

Automatic completion or algebraic balance is neither scientific approval nor evidence of the authors' native Ecopath balancing. Compare extracted values, transformed input, runtime changes and diagnostics before interpreting results. The [user guide](PPREstimation/USER_GUIDE.md) and [methods reference](sppr_methods.md) provide background; actual source behavior governs the distinctions above.
