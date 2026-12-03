# 941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)

## Source identity

Western and Central Pacific Warm Pool Option 1, WCP-2007, application to Taiwan (EEZ_157). Canonical Ecopath SHA-256 is `328330dc06ed3e96462995f1a04c1bdaa9747468af8bb4d9e4f57196b9cc1b03`. These bytes match the [authenticated Papua New Guinea donor](../../../../../EEZ_598/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model.json) and [same donor's scientific departures](../../../../../EEZ_598/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model_notes.md).

## Modeled period and area

Mixed source periods. The archived footprint covers about 43.26% of the EEZ_157 polygon. The intersection occupies about 1.94% of the full approximate footprint. The footprint ends at 15° N. The Taiwan reporting polygon includes southern waters inside it and northern waters outside it. The regional catch archive gives no catch share inside the footprint. Catch includes cool-water pelagic fish alongside substantial shelf, coastal and demersal landings.

## Departures from the publication

The inherited D_fixed_M0 variant preserves juvenile other-mortality flows. Small BET (group 11) retains P/B 1.4129713563375232 and EE 0.7898725981469387 from published values 0.834 and 0.644. Small YFT (group 12) retains P/B 2.5304972811160384 and EE 0.8816702937266387 from published values 1.983 and 0.849. The [donor source and runtime review](../../../../../EEZ_598/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model_validation/evidence/source_review/source_review.md) records the original adoption and source locators.

The completed runtime normalizes source YFT and piscivorous diet sums of 0.998 and 1.002, keeps documented GS exceptions, derives 24 missing biomass-accumulation values, uses computational zero for missing catch and migration, sets detritus EE from source 0.791 to 1, and includes synthetic import. Native multistanza dynamics remain outside the represented model.

## Evidence links

- [Regional overlap and source hashes](model_validation/evidence/geography/overlap.json)
- [Catch taxon mapping evidence](model_validation/evidence/mapping/taxon_mapping_audit.json)
- [Authenticated GE and TE runtime evidence](model_validation/evidence/source_review/runtime_review.json)
- [Signed regional selection validation](model_validation/validation.docx)
