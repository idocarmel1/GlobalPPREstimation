"""Flow pooling without constructors, rebalancing, diet normalization or re-flooring."""
from inventory import *
import importlib.util,gzip,copy
import numpy as np
import pandas as pd

def module(path,name):
 spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def visayan():
 inv=json.loads((STUDY/'evidence/current_inventory.json').read_text(encoding='utf-8'))
 r=next(r for r in inv['pairs'] if r['unit_id']=='LME_037');p=ROOT/r['model_path'];pkg=p.parent/'results/diagnostics/researcher_adjustments_20261114'
 reproducer=module(pkg/'reproduce.py','visayan_reproducer');calc,config=reproducer.construct_calculator()
 codec=module(pkg/'runtime_codec.py','visayan_codec');saved=codec.decode(json.loads(gzip.decompress((pkg/'runtime_before.json.gz').read_bytes())))
 if isinstance(saved,dict):saved_state=saved
 else:saved_state=vars(saved)
 for name in ['p','q','catch','M0','growth','egestion','respiration','_DC','_det_fate']:
  np.testing.assert_allclose(np.asarray(getattr(calc,name),dtype=float),np.asarray(saved_state[name],dtype=float),atol=1e-12,rtol=1e-12,equal_nan=True)
 return calc,config,codec,r

EXTENSIVE=['p','q','catch','predation','growth','immigration','emigration','net_migration','respiration','egestion','M0','det_export','external_mortality_export']
def aggregate(calc,blocks):
 ids=list(calc._groups_df.index);flat=[i for b in blocks for i in b];assert sorted(flat)==sorted(ids) and len(flat)==len(set(flat))
 regular=set(calc.get_Regular_seq());assert all(len(b)==1 or set(b)<=regular for b in blocks)
 # Keep original identifiers of the first member; basal source IDs never change.
 gids=[min(b) for b in blocks];H=pd.DataFrame(0.,index=gids,columns=ids)
 for g,b in zip(gids,blocks):H.loc[g,b]=1
 def pool(v):return H.dot(v.reindex(ids).astype(float))
 c=copy.deepcopy(calc)
 for key in ['balanced_model','_model','_ee_floor_base']:
  c.__dict__.pop(key,None)
 c._groups_df=calc._groups_df.loc[gids].copy(); c.n_groups=len(gids)
 for g,b in zip(gids,blocks):c._groups_df.loc[g,'group_name']=' + '.join(calc.seq2name[i] for i in b)
 for key in EXTENSIVE:
  if hasattr(calc,key):setattr(c,key,pool(getattr(calc,key)))
 Z=calc._DC.reindex(index=ids,columns=ids).mul(calc.q.reindex(ids),axis=0).fillna(0)
 Zc=H.dot(Z).dot(H.T); c._DC=Zc.div(c.q.replace(0,np.nan),axis=0).fillna(0)
 # Preserve basal structural rows exactly (not trophic consumption).
 for b in blocks:
  if len(b)==1 and b[0] not in regular:
   i=b[0];c._DC.loc[i]=H.dot(calc._DC.loc[i].reindex(ids)).values
 supply=calc.M0+calc.egestion
 routed=calc._det_fate.mul(supply,axis=0).fillna(0);rc=H.dot(routed)
 c._det_fate=rc.div((c.M0+c.egestion).replace(0,np.nan),axis=0).fillna(0)
 if hasattr(calc,'_discard_returns') and calc._discard_returns is not None:c._discard_returns=H.dot(calc._discard_returns.reindex(index=ids).fillna(0))
 c.EE=(1-c.M0/c.p).fillna(calc.EE.reindex(gids));c.GE=(c.p/c.q).replace([np.inf,-np.inf],np.nan).fillna(1);c.GS=(c.egestion/c.q).replace([np.inf,-np.inf],np.nan).fillna(0)
 alias={'growth':'biomass_accum','EE':'ee','GE':'ge','GS':'gs'}
 for k in EXTENSIVE+['EE','GE','GS']:
  if hasattr(c,k):c._groups_df[alias.get(k,k)]=getattr(c,k)
 for col in ['biomass','b']:
  if col in calc._groups_df:
   c._groups_df[col]=pool(calc._groups_df[col]);B=c._groups_df[col]
   for rate,flow in [('pb',c.p),('qb',c.q)]:
    if rate in c._groups_df:c._groups_df[rate]=flow/B
 c._groups_df['flow_to_det']=c.M0+c.egestion
 c.seq2name=c._groups_df.group_name.to_dict();c.name2seq={v:k for k,v in c.seq2name.items()}
 c.TL=c.get_TL(break_cycles=False,DET_as_PP=True);c._groups_df['tl']=c.TL
 c.is_balanced=c.is_model_balanced()[0]
 checks={k:float(abs(getattr(c,k).sum()-getattr(calc,k).sum())) for k in EXTENSIVE if hasattr(calc,k)}
 checks['Z_block_max_error']=float(np.max(abs(c._DC.loc[list(regular & set(gids))].mul(c.q,axis=0).fillna(0).reindex(index=gids,fill_value=0).loc[list(regular & set(gids))]-Zc.loc[list(regular & set(gids))]))) if regular & set(gids) else 0
 checks['routing_absolute_max_error']=float(np.max(abs(c._det_fate.mul(c.M0+c.egestion,axis=0)-rc)))
 for key in ['M0','egestion']:
  expected=H.dot(calc._det_fate.mul(getattr(calc,key),axis=0).fillna(0))
  checks[key+'_routing_max_error']=float(np.max(abs(c._det_fate.mul(getattr(c,key),axis=0)-expected)))
 assert max(checks.values())<1e-8,checks
 return c,H,checks

def main():
 c,config,codec,r=visayan(); blocks=[[i] for i in c._groups_df.index];coarse,H,checks=aggregate(c,blocks)
 diag_kw=dict(config['diagnostics']);base=c.diagnose_sppr(TE_option='TE',short=False,flat=False,return_sppr=True,**diag_kw);identity=coarse.diagnose_sppr(TE_option='TE',short=False,flat=False,return_sppr=True,**diag_kw)
 for x,y in zip(base[1:],identity[1:]):np.testing.assert_allclose(x.sort_index().sort_index(axis=1),y.sort_index().sort_index(axis=1),atol=1e-9,rtol=1e-10)
 dump(STUDY/'evidence/pilot_identity.json',{'status':'pass','checks':checks,'diagnostic':codec.encode(base[0]),'configuration':config,'source_model_sha256':r['model_sha256']})
 print('PILOT IDENTITY PASS',base[0]['status'],list(c._groups_df.columns))
if __name__=='__main__':main()
