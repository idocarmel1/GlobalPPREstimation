# Global catch and SPPR atlas implementation plan

**Status:** Proposed for review. Implementation has not started.

**Goal.** Account for every tonne of marine catch in a pinned global data release and assign each catch taxon an SPPR estimate under every main method. Use the atlas to count and report catch, and use each food web at the scale and in the habitat it represents.

## Proposed release scope

- **Pilot years:** 2015–2018, so the results can be compared with the current figures.
- **Main methods:** simple trophic chain, `SPPR_1995_TE0.1`, `new_TE_EEfix`, `new_GE`, and `new_WithEgestion`. With Egestion is included as the project's third direct food-web method. Keep the method list configurable.
- **Catch:** retain landings and discards separately from one pinned release. Publish both views and derive total catch from them.
- **Geography:** recover and version the intended atlas before freezing it. The archived catalog contains **167 regions**. Its polygons cover about **97% of the mapped ocean area**, with some overlap. The existing 84-region NPP reference is a different footprint. [Archived atlas catalog](../common_reference_data/atlas_source_context/catalog.json.gz)

The project will need three geographic identities: **the atlas reporting region, the source model’s study domain, and the area and habitat where that model is applied**. The existing region workbooks tie a selected model to a reporting unit. The global workflow needs to support several model applications within one atlas region and one model application across several atlas regions. [Project structure](structure.md)

## 1. Establish the global catch ledger

- Acquire one consistent gridded catch release for the pilot, with independent global totals from the **same release**. Pin the release, files, checksums, original taxon IDs, units, and spatial allocation documentation. Preserve sector or gear where supplied. Sea Around Us half-degree data are a candidate, subject to obtaining the actual cell files and checking what they contain. [Sea Around Us allocation methods](https://www.seaaroundus.org/catch-reconstruction-and-allocation-methods/)
- Normalize to a table keyed by `year`, `cell_id`, `source_taxon_id`, `catch_type`, and any available source strata. Keep the original catch label alongside the resolved taxonomic identity. Keep unidentified categories as catch records.
- Add a **gridded input adapter** beside the existing catch ingestion. Reuse unit and catch-basis conventions from `annual_catch.py`. Store the cell ledger in partitioned files suitable for batch processing. Keep regional spreadsheets as review and reporting surfaces. [Existing catch ingestion](../tools/scientific_code/SeaAroundUsExtraction/src/ppr_pipeline/annual_catch.py)
- **Acceptance check:** reconcile source and ledger tonnage by **year × source taxon × catch type** before assigning regions or SPPR. Investigate discrepancies at that level so positive and negative errors cannot cancel in the world total.

## 2. Turn the atlas into a single accounting geography

- Validate the polygons, normalize the dateline, and resolve overlaps with explicit precedence rules recovered from the atlas’s original design where available. Preserve EEZ and LME labels for overlays and summaries. Add supplementary regions for uncovered waters, distinguishing shelf from open ocean where that affects model choice.
- Build two versioned crosswalks: **catch cell → reporting region** and **catch cell × habitat → eligible model applications**. A boundary cell can be split when the spatial evidence supports it. Its allocation weights must sum to one, and the within-cell assumption must be documented. The same conservation check applies to disputed or overlapping polygons.
- Store the atlas revision, supplementary polygons and boundary rules under shared geography. Reuse the existing geometry cleaning and fractional coverage routines. Keep the original atlas catalog as provenance. [Geometry and coverage code](../tools/scientific_code/NPPExtraction/npp/regions.py)
- **Acceptance check:** every positive catch record has an atlas allocation. Regional totals sum back to the catch ledger. Test the dateline, disputed waters, small islands, gaps, and straddling cells. Check how sensitive the results are to boundary-cell allocation.

## 3. Build the food-web catalog and application rules

- Start with the **16 registered assignments**, deduplicating repeated model identities. Record each model’s study footprint and confidence, habitat, depth range, period, represented groups, source hash, calculation settings, and eligibility by method. The regional review belongs to the exact registered model application. A new atlas application gets its own evidence.
- Reuse the existing SPPR and diagnostic workflow. Screen the **230 local EcoBase candidates** against the largest remaining gaps in catch tonnes and expected PPR. Many candidates can remain inventory entries until their inputs, geography, and required methods are checked.
- Set explicit application rules for each combination of geography, habitat and catch group. For example, apply WCP-2007 to eligible pelagic catches across its Warm Pool domain, including waters in several atlas regions. Apply a shelf model to the taxa and habitats it represents within its supported footprint. Preserve approximate footprints and extrapolation limits in the application record. [Model registry](../Project.xlsx) · [Existing method coverage workflow](../tools/scientific_helpers/sppr/method_coverage.py)
- **Acceptance check:** reproduce saved group coefficients for benchmark models on the same inputs and settings. Keep diagnostic failure, provisional status, researcher exclusions and prior review attached to the coefficient they govern.

## 4. Assign SPPR to every catch taxon

Use a documented sequence for each catch record.

| Assignment | How it works |
|---|---|
| **Native model** | Use a food web within its study domain and supported habitat. Apply the reviewed taxon-to-group mapping and size or life-stage weights where available. |
| **Transferred model** | Use a screened donor selected by habitat, depth, oceanographic regime, taxonomic fit and period. Record the transfer and the alternative donors tested. |
| **Imputed estimate** | For poorly represented habitats or taxa, estimate a coefficient vector from comparable valid food webs. For unidentified catch labels, use a weighted mixture informed by identified catch in the same fishery and habitat, with broader mixtures tested where evidence is sparse. |

For model-based comparisons, use the **same donor or donor weights and the same taxon-to-group weights across methods**. Screen for a usable coefficient vector before choosing a donor. Compute the simple chain from catch-taxon trophic levels under its existing definition, including uncertainty in inferred trophic levels. Record the group weights, donor identity, coefficient, source scope, assignment type and diagnostic status so any estimate can be traced back.

**Project change.** Add an atlas assignment layer alongside the regional calculation code. Reuse existing matching conventions and model-level coefficients. Keep atlas donor choices and imputed coefficients in their own versioned tables. [Regional calculation code](../tools/project_core/calculations/regional.py) · [Existing size-allocation code](../tools/project_core/calculations/size_allocations.py)

**Acceptance check.** Quantify native, transferred, imputed and unresolved coverage separately for each method. A release described as *all catch, all methods* requires a finite, documented estimate for every positive catch record under each declared method. During development, unresolved records stay in the ledger with explicit reasons.

## 5. Calculate PPR and NPP on auditable footprints

- **PPR:** multiply wet-weight catch by the assigned SPPR, then apply the project’s `/9` carbon conversion once. Retain the phytoplankton, detritus and import contributions wherever the method supplies them. Preserve native method scopes and diagnostics.
- **NPP:** integrate the monthly satellite products over the atlas water mask, including waters with zero catch. Calculate the world denominator over the deduplicated ocean footprint and record retrieval gaps and any gap filling. Aggregate each NPP product to the required footprint before taking the ensemble median. Preserve the existing 84-region reference as its own published series. [Annual NPP extraction](../tools/scientific_code/NPPExtraction/npp/annual.py)
- **Reporting:** publish annual values and calculate multiyear and global ratios from summed PPR and NPP. Keep a **native-domain view** for comparisons at the scale of the original food webs. Label the **atlas view** as PPR associated with catches taken in each region. Estimating where the production supporting mobile catches originated would require spatial food-web transfers.
- **Acceptance check:** cell, taxon, atlas-region and world PPR totals reconcile wherever they aggregate the same catch records. Missing NPP leaves the PPR estimate available and the affected ratio unresolved.

## 6. Test the transfers before expanding the release

- **Reproduction:** match existing results on the original footprint and settings for the Warm Pool and a shelf model. Check that catch basis, exclusions, and carbon conversion each enter exactly once.
- **Holdout:** withhold whole ecosystems or model lineages and predict their coefficients from other donors. Measure catch-weighted PPR error and bias by habitat and method. This is the central test of whether transferring food webs works.
- **Sensitivity:** vary plausible donors, size-stage allocations, unidentified-catch mixtures, boundary-cell rules, and NPP products. Carry shared donor uncertainty across regions that use the same food web.
- **Prioritization:** rank the records driving uncertainty by **catch tonnes and PPR contribution**. Use that ranking to decide which models or taxon mappings to develop next. A small catch category can have substantial leverage, as the unidentified shark and billfish rows did under `new_TE`.

## 7. Publish the atlas as a separate project product

Add a dedicated global-atlas command under `tools/cli/` and an implementation module under `tools/project_core/`. Initially publish the pilot as a versioned research run with source manifests, catch and assignment tables, results, and QA. Extend the map and trends builder once the pilot checks pass. Add only compact coverage and result summaries to `Project.xlsx`, using the existing publication workflow. Regional `refresh` remains usable independently. [Project publication workflow](../tools/project_core/registry/publication.py) · [Map builder](../tools/project_core/maps/build_html.py)

The **first milestone** is a closed 2015–2018 catch ledger and a table showing which habitats and taxa have native model coverage, where transfer is required, and how many tonnes remain unsupported. That milestone tests the atlas as a basis for a global analysis before committing to a larger model-validation effort.
