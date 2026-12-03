from pilot import *
from itertools import combinations
import warnings,traceback,csv,time
from scipy.cluster.hierarchy import linkage,cut_tree
from tools.scientific_helpers.sppr.method_coverage import _load,_constructor,encode_lossless,_runtime

def read(p):return json.loads(p.read_text(encoding='utf-8'))
def savegz(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(gzip.compress(json.dumps(encode_lossless(x),ensure_ascii=False).encode('utf-8'),mtime=0))
def blocks_for(c,merges):
 used={i for b in merges for i in b};return sorted(merges+[[i] for i in c._groups_df.index if i not in used],key=min)
def diet_partitions(c,counts):
 ids=sorted(c.get_Regular_seq()); X=np.sqrt(c._DC.reindex(index=ids).fillna(0).to_numpy());tree=linkage(X,method='average',metric='euclidean',optimal_ordering=False)
 out=[]
 for nremove in counts:
  labs=cut_tree(tree,n_clusters=len(ids)-nremove).ravel();groups=[[ids[i] for i in range(len(ids)) if labs[i]==lab] for lab in sorted(set(labs))];out.append(blocks_for(c,groups))
 return out
def partitions(c,unit,protocol):
 result=[('identity',blocks_for(c,[]))];n=len(c.get_Regular_seq())
 for b in diet_partitions(c,sorted(set(max(1,int(n*x)) for x in protocol['diet_intensities']))):result.append(('diet guild',b))
 if unit=='LME_037':
  pairs=protocol['visayan_stage_pairs']
  for k in range(1,4):
   for selected in combinations(pairs,k):result.append(('same-taxon stage',blocks_for(c,list(selected))))
  for merges in protocol['visayan_taxonomic_hierarchy']:result.append(('taxonomic',blocks_for(c,merges)))
  first=blocks_for(c,pairs);stage,_,_=aggregate(c,first);orig={min(b):b for b in first}
  for b in diet_partitions(stage,[2,4,6,8,10]):result.append(('combined',[[i for g in bb for i in orig[g]] for bb in b]))
 return result
def admissible(d,s):
 return d['status']!='FAIL' and d['model_input']['is_model_balanced'] and d['balance']['is_balanced'] and d['divergence']['living_converges'] and d['divergence'].get('b_converges',True) and np.isfinite(s.to_numpy()).all() and s.to_numpy().min()>=-1e-10 and not d['model_input'].get('negative_detritus_stock_residuals')
def heterogeneity(c,blocks):
 total=float(c.q.loc[c.get_Regular_seq()].sum());value=0
 for b in blocks:
  if len(b)<2:continue
  w=c.q.loc[b].to_numpy();x=np.sqrt(c._DC.loc[b].to_numpy());mean=np.average(x,weights=w,axis=0);value+=float((w*((x-mean)**2).sum(axis=1)).sum())
 return value/total
def main():
 inv=read(STUDY/'evidence/current_inventory.json');pro=read(STUDY/'inputs/protocol.json');results=[];parents=[]
 targets=[pro['primary_parent']]+pro['qualified_candidates']
 if len(sys.argv)>1:
  targets=sys.argv[1:];results=read(STUDY/'results/experiments.json');old=read(STUDY/'evidence/parent_execution.json');parents=[r for r in old if r['unit_id'] not in targets];results=[r for r in results if r['parent'] not in targets]
  dump(STUDY/'evidence/adapter_attempts.json',old)
 for unit in targets:
  r=next(r for r in inv['pairs'] if r['unit_id']==unit);p=ROOT/r['model_path'];out=STUDY/'evidence'/unit;out.mkdir(parents=True,exist_ok=True)
  parent={'unit_id':unit,'model_id':r['model_id'],'model_sha256':sha(p),'cohort':'primary' if unit=='LME_037' else 'qualified WARN','configuration':r['configuration']}
  try:
   flags=r['current_replay_configuration'];parent['configuration']=flags
   if unit in ['LME_036','LME_047','LME_049']:
    from retained_loader import restore
    c,source,warn=restore(r)
   else:c,source,warn=_load(p,_constructor(flags,p),flags)
   parent['loading_warnings']=warn
   savegz(out/'effective_parent.json.gz',_runtime(c))
   kw={k:v for k,v in flags.get('diagnostics',{}).items() if k in ['det_collapse_mode','det_open_mode','det_theta','det_external_sppr','thresholds','fix_EE_0_cases']}
   kw.update(TE_option='TE',short=False,flat=False,return_sppr=True)
   # Freeze every partition before any new parent/variant result is inspected.
   parts=partitions(c,unit,pro); manifests=[{'experiment':f'{unit}_{i:03d}','type':typ,'blocks':b,'members':[[c.seq2name[j] for j in bb] for bb in b],'seed':None} for i,(typ,b) in enumerate(parts)]
   dump(out/'partitions.json',manifests);parent['partition_manifest_sha256']=sha(out/'partitions.json')
   catch=c.catch.copy();excluded=r['excluded_catch_groups'];assert all(x in c.name2seq for x in excluded)
   for name in excluded:catch.loc[c.name2seq[name]]=0
   parent['excluded_catch_groups']=excluded;parent['included_catch']=float(catch.sum());parent['excluded_catch']=float(c.catch.sum()-catch.sum());parent['group_count']=len(c._groups_df)-len(c.get_Import_seq());parent['consumer_count']=len(c.get_Regular_seq())
   base=c.diagnose_sppr(**kw);savegz(out/'parent_full_return.json.gz',base);d,s=base[:2]
   parent['diagnostic']=encode_lossless(d);parent['numerically_eligible']=bool(admissible(d,s))
   # Compare current exact calculation to retained all-source coefficients.
   saved=r['retained_TE']; mf=read(p.parent/'results/result_manifest.json');scopes=mf['method_coverage']['methods']['new_TE_EEfix']['scopes']['all']
   errors=[abs(float(s.loc[i].sum())-float(scopes[c.seq2name[i]]))/max(1,abs(float(scopes[c.seq2name[i]]))) for i in s.index]
   parent['saved_coefficient_max_relative_error']=max(errors);assert max(errors)<1e-8
   if not parent['numerically_eligible']:raise ValueError('Exact parent fails numerical gate; no variants run')
   parent['native_PPR_wet_weight_density']=float(catch.dot(s.sum(axis=1).reindex(catch.index)))
   parent['loadability']='exact effective state loaded and retained coefficients reproduced'
   for manifest,(typ,blocks) in zip(manifests,parts):
    row={'experiment':manifest['experiment'],'parent':unit,'model_id':r['model_id'],'cohort':parent['cohort'],'type':typ,'intensity':(len(c.get_Regular_seq())-sum(any(i in c.get_Regular_seq() for i in b) for b in blocks))/len(c.get_Regular_seq()),'parent_groups':parent['group_count'],'coarse_groups':len(blocks)-len(c.get_Import_seq()),'merge_sizes':json.dumps([len(b) for b in blocks if len(b)>1]),'diet_heterogeneity_lost':heterogeneity(c,blocks),'ratio':None}
    try:
     coarse,H,checks=aggregate(c,blocks);ret=coarse.diagnose_sppr(**kw);diag,sp=ret[:2]
     savegz(out/(row['experiment']+'_full_return.json.gz'),ret)
     savegz(out/(row['experiment']+'_flows.json.gz'),{'H':H,'groups':coarse._groups_df,'diet':coarse._DC,'det_fate':coarse._det_fate,'discard_returns':getattr(coarse,'_discard_returns',None),'catch_included':H.dot(catch),'conservation':checks})
     row.update(status='pass' if admissible(diag,sp) else 'diagnostic failure',grade=diag['status'],rho=diag['divergence']['rho_living'],max_conservation_error=max(checks.values()),strict_input=diag['model_input']['is_model_balanced'],strict_budget=diag['balance']['is_balanced'])
     if row['status']=='pass':
      P=float(H.dot(catch).dot(sp.sum(axis=1).reindex(H.index)));assert np.isfinite(P) and P>0
      row.update(ppr_detailed=parent['native_PPR_wet_weight_density'],ppr_coarse=P,ratio=parent['native_PPR_wet_weight_density']/P)
      if typ=='identity':assert abs(row['ratio']-1)<1e-10
    except Exception as e:row.update(status='exception',reason=str(e));dump(out/(row['experiment']+'_exception.json'),{'exception':traceback.format_exc()})
    results.append(row);print(row['experiment'],typ,row['status'],row['ratio'],flush=True)
   parent['status']='executed'
  except Exception as e:parent.update(status='unavailable',reason=str(e),traceback=traceback.format_exc());print(unit,'UNAVAILABLE',str(e),flush=True)
  parents.append(parent);dump(STUDY/'evidence/parent_execution.json',parents);dump(STUDY/'results/experiments.json',results)
 keys=sorted(set(k for r in results for k in r));
 with (STUDY/'results/experiments.csv').open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(results)
 dump(STUDY/'evidence/execution_identity.json',{'protocol_sha256':sha(STUDY/'inputs/protocol.json'),'code_hashes':{p.name:sha(p) for p in (STUDY/'code').glob('*.py')},'canonical_and_reports_unchanged':all(sha(ROOT/r['model_path'])==r['model_sha256'] and sha(ROOT/r['report_path'])==r['report_sha256'] for r in inv['pairs']),'project_unchanged':sha(ROOT/'Project.xlsx')==inv['project_sha256']})
if __name__=='__main__':main()
