"""Read-only current registration, canonical discovery and retained TE evidence."""
from pathlib import Path
import sys,json,hashlib
ROOT=Path(__file__).resolve().parents[4]; sys.path.insert(0,str(ROOT))
STUDY=Path(__file__).resolve().parents[1]
from tools.project_core.workbooks.workbooks import read_book,records
from tools.project_core.registry.discovery import resolve_model,region_directory
from tools.project_core.validation.researcher_review import read_report
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,d): p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2,ensure_ascii=False,default=lambda x:x.item()),encoding='utf-8')
def main():
 project=ROOT/'Project.xlsx'; before=sha(project); rows=records(read_book(project,sheets=['Models & coverage']),'Models & coverage','Models'); out=[]
 for r in rows:
  if r.get('researcher_review_status')!='Validated by researcher':continue
  p=resolve_model(region_directory(ROOT,r['unit_id']),r['model_id']); report=ROOT/r['validation_report_path']; mf=p.parent/'results/result_manifest.json'; m=json.loads(mf.read_text(encoding='utf-8'))
  rr={k:r.get(k) for k in ('unit_id','model_id','researcher_review_status','researcher_review_date','production_eligible')}
  rr.update(model_path=p.relative_to(ROOT).as_posix(),model_sha256=sha(p),report_path=report.relative_to(ROOT).as_posix(),report_sha256=sha(report),manifest_path=mf.relative_to(ROOT).as_posix(),manifest_sha256=sha(mf),registered_model_matches=sha(p)==r.get('reviewed_model_sha256'),registered_report_matches=sha(report)==r.get('validation_report_sha256'))
  rr['excluded_catch_groups']=json.loads(r.get('researcher_review_summary') or '{}').get('excluded_group_ids',[])
  try:
   name,date,summary=read_report(ROOT,report,r['model_id']);rr['signed_review']=summary;rr['signed_review_parse']='ok'
  except Exception as e:rr['signed_review_parse']=str(e)
  method=m.get('method_coverage',{}).get('methods',{}).get('new_TE_EEfix',{})
  rr['retained_TE']={k:v for k,v in method.items() if k!='scopes'}
  context=m.get('method_coverage',{}).get('method_contexts',{}).get('new_TE_EEfix') or m.get('method_coverage',{}).get('context',{})
  rr['configuration']=context.get('flags',m.get('effective_flags',{}))
  rr['current_replay_configuration']=m.get('effective_flags',{})
  rr['notes']=(p.parent/'model_notes.md').read_text(encoding='utf-8');rr['notes_sha256']=sha(p.parent/'model_notes.md')
  d=method.get('diagnostics',{});f=method.get('retained_diagnostics_flat',{})
  rr['checks']={'grade':d.get('status',f.get('status')),'strict_input':d.get('model_input',{}).get('is_model_balanced',f.get('model_input_is_model_balanced')),'strict_budget':d.get('balance',{}).get('is_balanced',f.get('balance_is_balanced')),'rho':d.get('divergence',{}).get('rho_living',f.get('divergence_rho_living')),'near_zero_TE':d.get('divergence',{}).get('near_singular_te',f.get('divergence_near_singular_te'))}
  rr['loadability']='retained executed state; fresh reconstruction not yet tested'
  out.append(rr)
 assert sha(project)==before
 dump(STUDY/'evidence/current_inventory.json',{'project_sha256':before,'pairs':out,'disqualified':[{'unit_id':r['unit_id'],'model_id':r['model_id']} for r in rows if r.get('researcher_review_status')=='Disqualified by researcher'],'project_unchanged':True})
 print([(r['unit_id'],r['checks'],r['signed_review_parse'],r['registered_model_matches'],r['registered_report_matches']) for r in out])
if __name__=='__main__':main()
