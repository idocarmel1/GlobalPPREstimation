const PPRReviewGroupScope=(()=>{
  // Exact group names from the registered model reviews. Match the whole name
  // so mixed groups and other signed exclusions keep their existing defaults.
  const mammalGroups=new Set([
    'baleenwhales','blue whale','cetaceans','dolphins','fin whale','fur seals',
    'gray whale','harbor seals','humpback whale','m. mammals','marine mammals',
    'mesopelagic dolphins','minke whale','other mammals','pinnipeds','porpoises',
    'resident orcas','sea lions','seals','sperm whale','spotted dolphin',
    'toothed whales','toothed whales (all)','toothedwhales','transient orcas'
  ]);
  const isMammal=id=>mammalGroups.has(id.trim().toLowerCase());
  const signedExclusions=model=>model?.researcher_review?.excluded_group_ids??model?.display_ppr_excluded_group_ids??[];
  const defaultExclusions=model=>signedExclusions(model).filter(id=>!isMammal(id));
  const restoredMammals=model=>signedExclusions(model).filter(isMammal);
  return {defaultExclusions,restoredMammals};
})();
