# Research studies

Placement follows purpose and ownership. `human/` contains researcher-owned experiments and method comparisons; `agents/` contains supporting audits, baselines, reviews and integration evidence. Agent assistance does not change study ownership. Neither category implies scientific approval.

Each study remains one complete package, with its existing inputs, code, results and evidence. Historical statements, manifests and execution records retain their original meaning and recorded paths. Resolve old paths through [the source disposition ledger](../common_reference_data/provenance/source_paths.csv), rather than executing frozen scripts against live data.

Current scientific inputs, results and validation reports remain model-local under `regions/`. New temporary preparation runs use the work locations in [the project contract](../explainers/agents/project_contract.md).

The current validated comparison cohort contains seven model-region pairs following the 18 October 2026 withdrawal of `(LME_028, 28_646_Guinea_(1998))`. The three `20261018_validated7` studies below refit the analyses against that cohort and record their own source hashes. The corresponding 16 October studies retain their dated eight-model results and are not current-cohort estimates. The [updated trophic aggregation analysis](../regions/LME/LME_028/work/2026-10-18_121535_trophic_aggregation_validated7/README.md) supplies the shared catch and scenario evidence.

| Category | Study |
|---|---|
| agents | [atlas_development_2026_09](agents/atlas_development_2026_09/README.md) |
| agents | [balanced_model_map_audit_20260929](agents/balanced_model_map_audit_20260929) |
| agents | [catch_extraction_baseline_2026_09](agents/catch_extraction_baseline_2026_09) |
| agents | [diet_reextraction_20261002](agents/diet_reextraction_20261002) |
| agents | [diet_source_audit_20261002](agents/diet_source_audit_20261002) |
| agents | [ewe_key_run_inventory_20261014](agents/ewe_key_run_inventory_20261014/README.md) |
| agents | [fishing_pressure_regional_drivers_20261115](agents/fishing_pressure_regional_drivers_20261115/README.md) — frozen figure reproduction, signed group/taxon contributions and retained diet-pathway explanation for North Sea, California Current and Indonesian Sea |
| agents | [npp_extraction_2026_09](agents/npp_extraction_2026_09/README.md) |
| agents | [regional_baseline_2026_09](agents/regional_baseline_2026_09/README.md) |
| agents | [regional_ge_integration_20260928](agents/regional_ge_integration_20260928) |
| agents | [regional_selection_review_20260928](agents/regional_selection_review_20260928) |
| agents | [review_confidence_reference_20261002](agents/review_confidence_reference_20261002) |
| agents | [selected_regions_validation_20260930](agents/selected_regions_validation_20260930) |
| agents | [size_allocation_20260929](agents/size_allocation_20260929) |
| agents | [sppr_baseline_2026_09](agents/sppr_baseline_2026_09) |
| agents | [warm_pool_candidate_review_20260928](agents/warm_pool_candidate_review_20260928) |
| human | [discard_sensitivity_2026_09_10](human/discard_sensitivity_2026_09_10/README.md) |
| human | [discard_sensitivity_expanded_2026_09_10](human/discard_sensitivity_expanded_2026_09_10/README.md) |
| human | [ppr_taxonomic_resolution_20261016](human/ppr_taxonomic_resolution_20261016/README.md) |
| human | [ppr_taxonomic_resolution_GE_20261016](human/ppr_taxonomic_resolution_GE_20261016/README.md) |
| human | [sppr_trophic_level_20261016](human/sppr_trophic_level_20261016/README.md) |
| human | [ppr_taxonomic_resolution_20261018_validated7](human/ppr_taxonomic_resolution_20261018_validated7/README.md) |
| human | [ppr_taxonomic_resolution_GE_20261018_validated7](human/ppr_taxonomic_resolution_GE_20261018_validated7/README.md) |
| human | [sppr_trophic_level_20261018_validated7](human/sppr_trophic_level_20261018_validated7/README.md) |
| human | [te_mean_comparison_2026_09_11](human/te_mean_comparison_2026_09_11) |
| human | [aggregated_transfer_efficiency_20261018](human/aggregated_transfer_efficiency_20261018/README.md) |
| human | [Fishing pressure and catch rates, 21 November 2026](human/pressure_cpue_shortlist_20261121/README.md) — common-catch PPR/NPP, fleet-specific CPUE and stock biomass windows for the North Sea, California Current and Patagonian Shelf |
| human | [global_ppr_method_design_20261115](human/global_ppr_method_design_20261115/README.md) — theoretical discussion drafts; no model runs |
| human | [method3_flow_aggregation_20261115](human/method3_flow_aggregation_20261115/README.md) — flow-preserving TE aggregation; native-catch ratios, failed partitions, source/configuration audit and parent-held-out checks |
| human | [ge_floor_sensitivity_20261119](human/ge_floor_sensitivity_20261119/README.md) — GE and TE regional PPR at 50 growth-efficiency floors and the baseline for 15 researcher-validated Ecopath food webs |
| human | [ge_ee_default_comparison_20261119](human/ge_ee_default_comparison_20261119/README.md) — GE-first and EE-second defaults versus the retained baselines, with all groups and with the HTML inclusion mask |
| human | [method1_taxon_transport_20261115](human/method1_taxon_transport_20261115/README.md) — TE/GE anchored transport; all 16 registered pairs audited, explicit numerical gaps and 1950–2019 results |

The split was adopted on 8 October 2026. `size_allocation_20260929` is supporting mapping/integration evidence under `agents/`. A later ownership change should move the whole package, update this index and record the relocation; it must not duplicate the study.
