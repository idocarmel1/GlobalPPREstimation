from inventory import *
import gzip,numpy as np,pandas as pd
from tools.scientific_helpers.sppr.audited_runtime import decode_lossless
def load(p):return decode_lossless(json.loads(gzip.decompress(p.read_bytes())))
def main():
 parents=json.loads((STUDY/'evidence/parent_execution.json').read_text(encoding='utf-8'));checks=[];influence=[]
 for parent in parents:
  unit=parent['unit_id'];home=STUDY/'evidence'/unit
  if not (home/'parent_full_return.json.gz').exists():continue
  d,s,A,L=load(home/'parent_full_return.json.gz');state=load(home/'effective_parent.json.gz')
  # effective_parent stores an already lossless-encoded runtime; decode second layer.
  if isinstance(state,dict) and state.get('type'):state=decode_lossless(state)
  g=state['_groups_df'];living=list(g.index[g.trophic_info=='Regular']);basal=[i for i in s.index if i not in living];q=state['q'];p=state['p'];M=state['M0'];dc=state['_DC'];te=(p-M)/q
  assert (te.loc[living]>0).all()
  a=dc.loc[living,living].div(te.loc[living],axis=0).to_numpy();ab=dc.loc[living,basal].div(te.loc[living],axis=0).to_numpy();cost=pd.Series(1.,index=basal)
  direct=list(g.index[g.trophic_info.isin(['PP','Import'])]);det=list(g.index[g.trophic_info=='DET'])
  returns=state.get('_discard_returns');assert returns is None or np.max(abs(returns.to_numpy()))==0
  for j in det:cost.loc[j]=float(((M+state['egestion']).loc[direct]*state['_det_fate'].loc[direct,j]).sum()/q[j])
  dense=np.linalg.solve(np.eye(len(living))-a,ab@cost.to_numpy());err=float(np.max(abs(dense-s.sum(axis=1).loc[living].to_numpy())/np.maximum(1,abs(dense))))
  assert err<1e-8
  identity=load(home/(unit+'_000_full_return.json.gz'))
  identerr=float(np.max(abs(identity[1].reindex(index=s.index,columns=s.columns).to_numpy()-s.to_numpy())/np.maximum(1,abs(s.to_numpy()))));assert identerr<1e-8
  checks.append({'parent':unit,'independent_dense_TE_relative_error':err,'no_merge_source_matrix_relative_error':identerr,'rho':float(max(abs(np.linalg.eigvals(a))))})
  catch=state['catch'].copy()
  for name in parent['excluded_catch_groups']:catch.loc[state['name2seq'][name]]=0
  total=float(catch.dot(s.sum(axis=1).reindex(catch.index)))
  if total>0:
   backward=catch.loc[living].to_numpy()@np.linalg.inv(np.eye(len(living))-a)
   elastic=-backward*dense/total
   for i,e in zip(living,elastic):influence.append({'parent':unit,'group_id':int(i),'group':state['seq2name'][i],'TE':float(te[i]),'included_catch':float(catch[i]),'PPR_elasticity_to_TE':float(e),'near_zero_TE':bool(te[i]<.001),'interpretation':'local derivative at fixed diets and basal costs; no parameter changes or rerun'})
 # Analytic zero-effect control: fixed source costs, no feedback, catch/output shares equal.
 Q=np.array([100.,300.]);TE=np.array([.1,.2]);Z=np.array([[75.,25.],[75.,225.]]);basal=np.array([1.,2.]);O=Q*TE;catch=.1*O
 fine=Z@basal/O;coarse=Z.sum(axis=0)@basal/O.sum();ratio=float(catch@fine/(catch.sum()*coarse));assert abs(ratio-1)<1e-14
 dump(STUDY/'evidence/independent_verification.json',{'checks':checks,'known_zero_effect_ratio':ratio,'known_zero_effect_inputs':{'Q':Q.tolist(),'TE':TE.tolist(),'Z':Z.tolist(),'basal_cost':basal.tolist(),'catch':catch.tolist()},'status':'pass'})
 dump(STUDY/'results/TE_influence.json',influence)
 pd.DataFrame(influence).to_csv(STUDY/'results/TE_influence.csv',index=False)
 print('independent checks',len(checks),'max error',max(x['independent_dense_TE_relative_error'] for x in checks));print('near-zero groups',[(x['parent'],x['group'],x['PPR_elasticity_to_TE']) for x in influence if x['near_zero_TE']])
if __name__=='__main__':main()
