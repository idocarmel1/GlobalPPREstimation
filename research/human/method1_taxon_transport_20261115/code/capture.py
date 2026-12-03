"""Read-only capture of the 16 registered pairs. No model construction or workbook writes."""
from pathlib import Path
import sys,json,hashlib,zipfile,math
S=Path(__file__).resolve().parents[1]; R=S.parents[2]; sys.path.insert(0,str(R))
from tools.project_core.registry.discovery import discover_models,region_directory
from tools.project_core.validation.researcher_review import table_rows
H={}
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def reg(p):
 p=Path(p); H[p.relative_to(R).as_posix()]=sha(p); return p
def read(p): return json.loads(reg(p).read_text(encoding='utf-8-sig'))
def rows(z,s,t): return [r for _,r in table_rows(z,s,t)[3]]
def num(x):
 try: return float(x) if x not in (None,'') else None
 except (ValueError,TypeError): return None
def save(p,x): p.write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf8')
with zipfile.ZipFile(reg(R/'Project.xlsx')) as z:
 cohort=[r for r in rows(z,'Models & coverage','Models') if r.get('researcher_review_status')=='Validated by researcher']
index=read(R/'research/human/global_ppr_method_design_20261115/evidence/method_03_candidates.json')
assert {(r['unit_id'],r['model_id']) for r in cohort}=={(r['unit_id'],r['model_id']) for r in index['candidates']}
assert len(cohort)==16
out=[]
for r in cohort:
 uid,mid=r['unit_id'],r['model_id']; folder=region_directory(R,uid); model=discover_models(folder)[mid]
 source=read(model); man=read(model.parent/'results/result_manifest.json'); report=reg(R/r['validation_report_path'])
 assert sha(model)==r['reviewed_model_sha256']==man['canonical_model_sha256'],uid
 assert sha(report)==r['validation_report_sha256'],uid
 snapshot=reg(model.parent/'results/regional_snapshot.xlsx'); assert sha(snapshot)==man['snapshot_sha256'],uid
 notes=model.parent/'model_notes.md';reg(notes)
 # Preserve complete audited settings and hash-check every manifest-bound local evidence reference.
 def refs(obj):
  if isinstance(obj,dict):
   if obj.get('relative_path') and obj.get('sha256'):
    p=model.parent/obj['relative_path']; assert sha(reg(p))==obj['sha256'],str(p)
   for v in obj.values(): refs(v)
  elif isinstance(obj,list):
   for v in obj: refs(v)
 refs(man.get('effective_flags',{}))
 with zipfile.ZipFile(reg(folder/(uid+'.xlsx'))) as z:
  settings={x['field']:x.get('value') for x in rows(z,'Overview','Settings')}
  assert settings['selected_model_id']==mid and settings['results_model_id']==mid,uid
  catches=rows(z,'Catch','Catch');taxa=rows(z,'Classic PPR','Taxa'); mappings=rows(z,'PPR','Matching')
  current_coeff=rows(z,'Selected model groups','Group SPPR')
 with zipfile.ZipFile(snapshot) as z: saved=rows(z,'Selected model groups','Group SPPR')
 coeff={(x['group'],x['method']):num(x.get('sppr')) for x in saved if x.get('scope')=='all' and x.get('model_id')==mid}
 current={(x['group'],x['method']):num(x.get('sppr')) for x in current_coeff if x.get('scope')=='all' and x.get('model_id')==mid}
 methods={}
 for label,key in [('TE','new_TE_EEfix'),('GE','new_GE'),('base','SPPR_1995_TE0.1')]:
  o=man.get('method_coverage',{}).get('methods',{}).get(key,{})
  vals=o.get('scopes',{}).get('all',{})
  for g,v in vals.items():
   for c in (coeff,current):
    a=c.get((g,key)); assert (a is None and v is None) or (a is not None and v is not None and math.isclose(a,v,rel_tol=1e-11,abs_tol=1e-11)),(uid,g,key,a,v)
  diag=o.get('diagnostics') or o.get('retained_diagnostics_flat') or {}
  status=o.get('annual_status',{}).get('all','missing')
  # Conservative analytical gate: explicit failed budget/production restrictions are not numerical eligibility.
  problem=any(t in status.lower() for t in ['fail','production-ineligible','strict mass balance false','unavailable']) or (label!='base' and diag.get('status') in ('FAIL','NOT_RUN',None))
  tier='restricted' if problem else ('eligible' if status=='ok' else 'provisional' if status.startswith('provisional:') else 'restricted')
  methods[label]={'key':key,'values':vals,'annual_status':status,'diagnostics':diag,'tier':tier,'execution_status':o.get('status'),'evidence':o.get('evidence')}
 review=json.loads(r['researcher_review_summary']); excluded=review.get('excluded_group_ids',[])
 ts={x['taxon']:{'tl':num(x.get('tl')),'sppr':num(x.get('sppr')),'source':x.get('tl_source')} for x in taxa}
 allocations=[]
 for x in mappings:
  if x.get('model_id')==mid and x.get('group') and num(x.get('weight')) is not None:
   allocations.append({'taxon':x['taxon'],'group':x['group'],'weight':num(x['weight']),'excluded':x['group'] in excluded,'confidence':x.get('confidence'),'evidence':x.get('evidence'),'explanation':x.get('explanation')})
 catches=[{'taxon':x['taxon'],'basis':x['catch_basis'],'unidentified':x.get('unidentified'),'values':[num(x.get(str(y))) for y in range(1950,2020)]} for x in catches]
 out.append({'unit':uid,'model_id':mid,'parent':mid,'name':settings.get('region_name',uid),'registry':r,'settings':settings,'source_groups':source['group'],'review':review,'manifest':man,'model_path':model.relative_to(R).as_posix(),'notes':notes.read_text(encoding='utf8'),'methods':methods,'taxa':ts,'allocations':allocations,'catch':catches})
 print(uid,{k:v['tier'] for k,v in methods.items()},flush=True)
assert len({x['parent'] for x in out})==14
assert all(sha(R/p)==h for p,h in H.items()),'Concurrent source change; recapture required'
save(S/'inputs/cohort_data.json',out);save(S/'inputs/source_hashes.json',H)
save(S/'evidence/capture_verification.json',{'registered_pairs':16,'ecological_parents':14,'source_files':len(H),'source_hashes_rechecked':True,'selected_results_identity_match':True,'manifest_snapshot_current_coefficients_reconciled':True,'solver_runs':0,'workbook_writes':0})
