"""Independent design-matrix fit and direct annual taxon sums, plus source/link checks."""
from pathlib import Path
import csv,json,math,hashlib,re,sys
import numpy as np
S=Path(__file__).resolve().parents[1];R=S.parents[2];O=S/'results'
def read(p):return json.loads(p.read_text(encoding='utf8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,x):p.write_text(json.dumps(x,indent=2,ensure_ascii=False,allow_nan=False),encoding='utf8')
def pos(x):return isinstance(x,(int,float)) and math.isfinite(x) and x>0
def close(a,b):assert math.isclose(float(a),float(b),rel_tol=2e-10,abs_tol=1e-6),(a,b)
D=read(S/'inputs/cohort_data.json');F=read(O/'fits.json');H=read(S/'inputs/source_hashes.json');geo=read(S/'inputs/combined_domain.json')
assert all(sha(R/p)==h for p,h in H.items()),'Live source changed'
assert sha(R/geo['source'])==geo['sha256']
alloc={};fitchecks=[];annualchecks=0;gaps=0
for d in D:
 catches={c['taxon']:np.array([np.nan if v is None else v for v in c['values']]) for c in d['catch'] if c['basis']=='catch'};rr=[]
 for a in d['allocations']:
  if a['group'] in d['review']['excluded_group_ids']:continue
  t=d['taxa'].get(a['taxon'],{}).get('sppr');g=d['methods']['base']['values'].get(a['group'])
  rr.append({'group':a['group'],'catch':catches.get(a['taxon'],np.full(70,np.nan))*a['weight'],'taxon':t,'classic':g,'delta':math.log10(t/g) if pos(t) and pos(g) else None,**{m:d['methods'][m]['values'].get(a['group']) for m in ('TE','GE')}})
 alloc[d['unit']]=rr
def admitted(d,m,pop):return d['methods'][m]['tier']=='eligible' or pop=='conditional' and d['methods'][m]['tier']=='provisional'
def support(d,m,pop,common=False):return [r for r in alloc[d['unit']] if r['delta'] is not None and pos(r[m]) and (not common or pos(r['TE']) and pos(r['GE']) and admitted(d,'TE',pop) and admitted(d,'GE',pop))] if admitted(d,m,pop) else []
for key,f in F.items():
 records={}
 for d in D:
  m=f['method']
  if not admitted(d,m,f['population']):continue
  for g in d['source_groups']:
   n=g['group_name'];base=d['methods']['base']['values'].get(n);v=d['methods'][m]['values'].get(n)
   if str(g.get('pp')) not in ('0','0.0') or n in d['review']['excluded_group_ids'] or not pos(base) or not pos(v):continue
   records[d['parent'],n]=(1+math.log10(base),math.log10(v))
 parents=sorted({p for p,g in records});counts={p:sum(k[0]==p for k in records) for p in parents};X=[];y=[];w=[]
 for (p,g),(t,z) in records.items():X.append([t]+[float(p==q) for q in parents]);y.append(z);w.append(1/counts[p])
 X=np.array(X);y=np.array(y);w=np.sqrt(w);beta=np.linalg.lstsq(X*w[:,None],y*w,rcond=None)[0];close(beta[0],f['slope'])
 for p,a in zip(parents,beta[1:]):close(a,f['intercepts'][p])
 fitchecks.append({'fit':key,'independent_slope':float(beta[0]),'n_parents':len(parents),'n_groups':len(records)})
index={d['unit']:d for d in D}
annual=list(csv.DictReader((O/'annual_regions.csv').open(encoding='utf8')))
cache={}
for r in annual:
 key=(r['population'],r['accounting'],r['unit'],r['support']);j=int(r['year'])-1950
 if key not in cache:
  pop,m,uid,sup=key;d=index[uid];rr=support(d,m,pop,sup=='cross_method_common');b=F[pop+'_'+m]['slope']
  if rr:
   C=np.array([a['catch'] for a in rr]);v=np.array([a[m] for a in rr]);delta=np.array([a['delta'] for a in rr]);pred=(C.T@(v*10**(b*delta)))/9;baseline=C.T@v/9;chain=C.T@np.array([a['taxon'] for a in rr])/9;classic=C.T@np.array([a['classic'] for a in rr])/9;covered=C.sum(axis=0)
   cache[key]=[pred,baseline,chain,classic,covered]
  else:cache[key]=None
 expected=cache[key]
 if expected is None:assert not r['method1_tC'];gaps+=1;continue
 for col,a in zip(['method1_tC','uncorrected_tC','taxon_chain_tC','grouped_base_tC','supported_catch_t'],expected):
  if np.isfinite(a[j]):close(r[col],a[j]);annualchecks+=1
  else:assert not r[col]
totals=list(csv.DictReader((O/'annual_LME_totals.csv').open(encoding='utf8')))
for t in totals:
 rr=[r for r in annual if all(r[k]==t[k] for k in ('population','accounting','support','year')) and r['unit'] in geo['selected_LMEs'] and r['method1_tC']]
 assert int(t['n_pairs'])==len(rr)
 for col in ['method1_tC','uncorrected_tC','taxon_chain_tC','grouped_base_tC','supported_catch_t']:close(t[col],sum(float(r[col]) for r in rr))
 assert t['full_16_pair_total_tC']==''
# Reconstruct group/year totals from exact decomposition and check network-PPR weights.
dec=list(csv.DictReader((O/'annual_decomposition.csv').open(encoding='utf8')));bins={}
for r in dec:
 close(float(r['mean_shift'])*float(r['Jensen_spread']),r['factor']);assert float(r['Jensen_spread'])>=1-1e-12
 key=(r['population'],r['accounting'],r['unit'],r['year']);z=bins.setdefault(key,[0.,0.,0.]);z[0]+=float(r['method1_tC']);z[1]+=float(r['baseline_tC']);z[2]+=float(r['network_contribution_weight'])
for key,z in bins.items():
 pop,m,uid,y=key;rr=cache[pop,m,uid,'method_support'];j=int(y)-1950;close(z[0],rr[0][j]);close(z[1],rr[1][j]);close(z[2],1)
# Structural identity on actual taxon records, without assuming regional N*T/G.
identities=0
for d in D:
 for m in ('TE','GE'):
  rr=support(d,m,'conditional')
  for g in set(a['group'] for a in rr):
   aa=[a for a in rr if a['group']==g];C=np.array([a['catch'] for a in aa]);N=C.sum(axis=0)*aa[0][m]/9;G=C.sum(axis=0)*aa[0]['classic']/9;T=sum((a['catch']*a['taxon']/9 for a in aa),np.zeros(70));U=sum((a['catch']*a[m]*10**a['delta']/9 for a in aa),np.zeros(70));mask=G>0
   assert np.allclose(U[mask],N[mask]*T[mask]/G[mask],rtol=1e-10,atol=1e-6);identities+=int(mask.sum())
# Preserve sensitivity predictions on a fixed combined support for each population.
sens=list(csv.DictReader((O/'calibration_sensitivity.csv').open(encoding='utf8')));sr=[]
for pop in ('eligible','conditional'):
 for m in ('TE','GE'):
  variants=[(x['calibration']+' / '+x['weight'],float(x['slope']),0.) for x in sens if x['population']==pop and x['method']==m]
  variants += [('identity b=0',0.,0.),('unit slope b=1',1.,0.),('taxon TL -0.2',F[pop+'_'+m]['slope'],-.2),('taxon TL +0.2',F[pop+'_'+m]['slope'],.2)]
  for name,b,shift in variants:
   pred=baseline=0.;n=0
   for d in D:
    if d['unit'] not in geo['selected_LMEs']:continue
    rr=support(d,m,pop,True)
    if not rr:continue
    n+=1
    pred+=sum(a['catch'][-1]*a[m]*10**(b*(a['delta']+shift))/9 for a in rr);baseline+=sum(a['catch'][-1]*a[m]/9 for a in rr)
   if b==0:close(pred,baseline)
   sr.append({'population':pop,'accounting':m,'scenario':name,'slope':b,'taxon_TL_shift':shift,'year':2019,'n_pairs':n,'method1_tC':float(pred),'own_baseline_tC':float(baseline),'ratio':float(pred/baseline),'interpretation':'structural or calibration sensitivity, not a confidence bound'})
with (O/'sensitivity_totals.csv').open('w',newline='',encoding='utf8') as fp:w=csv.DictWriter(fp,fieldnames=sr[0]);w.writeheader();w.writerows(sr)
links=0
for p in O.glob('*.html'):
 txt=p.read_text(encoding='utf8')
 for href in re.findall(r'(?:href|src)="([^"]+)"',txt):
  if href.startswith(('#','http','data:')):continue
  dest=(p.parent/href.split('#')[0]).resolve()
  if dest.name=='independent_verification.json':continue
  assert dest.exists(),(p.name,href);links+=1
assert len(D)==16 and len({d['parent'] for d in D})==14
save(S/'evidence/independent_verification.json',{'status':'PASS','source_files_unchanged':len(H),'source_hashes_rechecked':True,'independent_design_matrix_fits':fitchecks,'annual_numeric_comparisons':annualchecks,'restricted_or_unsupported_annual_gaps':gaps,'groupwise_b1_identity_checks':identities,'decomposition_checks':len(dec),'links_checked':links,'combined_geography':geo,'canonical_writes':0,'solver_calls':0,'python':sys.version})
save(S/'evidence/reproduction_hashes.json',{p.relative_to(S).as_posix():sha(p) for part in ['code','inputs'] for p in (S/part).rglob('*') if p.is_file() and '__pycache__' not in str(p)})
print(json.dumps({'status':'PASS','annual_checks':annualchecks,'b1_checks':identities,'links':links}))
