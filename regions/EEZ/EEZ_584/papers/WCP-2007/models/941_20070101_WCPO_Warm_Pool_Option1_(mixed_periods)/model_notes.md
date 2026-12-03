# Warm Pool Option 1 in the Marshall Islands

## Source identity

Allain et al. (2007), WCPFC-SC3-EB SWG/IP-8. The exact 941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods) model is transferred from EEZ_598. Canonical model SHA-256 328330dc06ed3e96462995f1a04c1bdaa9747468af8bb4d9e4f57196b9cc1b03. The 31 source groups are distinct from the runtime diet-import node.

## Modeled period and area

Mixed source periods. Section 2.2 specifies 110–180°E and 15°S–15°N. About 92% of the Marshall Islands EEZ area lies within these bounds. Fixed model coefficients transfer across the full archived regional catch series. The pooled pelagic structure only partially represents coastal and reef fisheries.

## Departures from the publication

The accepted juvenile bigeye and yellowfin P/B and EE changes and their rationale are preserved in the [donor notes](../../../../../EEZ_598/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model_notes.md). This application changes no model parameters. The audited completed state retains normalized source diet roundoff, missing/default GS treatments, derived biomass accumulation for 24 groups, missing forage and baby catch completed as numerical zero, detritus EE set to one, and synthetic import. Numerical zero from completion does not imply an observed source zero. Native EwE stanza dynamics were not reproduced. Exact published values and outstanding limitations are in the [donor source review](../../../../../EEZ_598/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model_validation/evidence/source_review/source_review.md).

The authenticated GE/TE run completed the 0.03 GE floor before the 0.1 EE floor at a strict 0.1 threshold. Both stages route their changed flows to the same external nonfishery sink. The researcher approved the use of this model as the EEZ pelagic proxy. Strict balance failure and the native diagnostic warnings remain documented.

## Evidence links

- [Canonical JSON](model.json)
- [Paper](../../sources/download-0adcf55e.pdf)
- [Source and runtime provenance](inputs/provenance.json)
- [Validation report](model_validation/validation.docx)
- [Taxon mapping appendix](model_validation/taxon_mapping.xlsx)
- [Evidence index](model_validation/evidence/evidence_index.json)
