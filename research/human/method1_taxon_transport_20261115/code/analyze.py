"""Independent TE/GE anchored transport; frozen audited data, no ecosystem solver."""
from pathlib import Path
import json,csv,math,hashlib,sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
S=Path(__file__).resolve().parents[1]; R=S.parents[2]; O=S/'results'
D=json.loads((S/'inputs/cohort_data.json').read_text(encoding='utf8'))
DOMAIN=json.loads((S/'inputs/combined_domain.json').read_text(encoding='utf8'))['selected_LMEs']
Y=np.arange(1950,2020); rng=np.random.default_rng(20261115)
def save(name,x): (O/name).write_text(json.dumps(x,indent=2,ensure_ascii=False,allow_nan=False),encoding='utf8')
def csvsave(name,rows):
 with (O/name).open('w',newline='',encoding='utf8') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def positive(x): return isinstance(x,(int,float)) and math.isfinite(x) and x>0
def finite(x): return isinstance(x,(int,float)) and math.isfinite(x)
def arr(v):return np.array([x if finite(x) else np.nan for x in v],float)
def nullable(x): return float(x) if np.isfinite(x) else None
GROUPS=[]; ALLOCS={}; AUDIT=[]; checks=[]
for d in D:
 uid=d['unit']; methods=d['methods']; catches={(c['taxon'],c['basis']):arr(c['values']) for c in d['catch']}
 assert len(catches)==len(d['catch']),uid
 for (tax,basis),a in catches.items():
  if basis=='catch' and (tax,'landings') in catches and (tax,'discards') in catches:
   assert np.allclose(a,catches[tax,'landings']+catches[tax,'discards'],rtol=1e-9,atol=1e-6,equal_nan=True),(uid,tax)
 sums={}; alloc=[]
 for a in d['allocations']:
  sums[a['taxon']]=sums.get(a['taxon'],0)+a['weight']
  assert a['weight']>=0
  if a['excluded']:continue
  c=catches.get((a['taxon'],'catch'),np.full(70,np.nan))*a['weight']
  ts=d['taxa'].get(a['taxon'],{}).get('sppr');gs=methods['base']['values'].get(a['group'])
  # Retain operative taxon and group chain conventions exactly.
  alloc.append({**a,'c':c,'taxon_s':ts,'TL':1+math.log10(ts) if positive(ts) else None,'G':gs,'T':1+math.log10(gs) if positive(gs) else None,'TE':methods['TE']['values'].get(a['group']),'GE':methods['GE']['values'].get(a['group'])})
 assert all(abs(w-1)<1e-7 for w in sums.values()),uid
 ALLOCS[uid]=alloc
 for g in d['source_groups']:
  name=g['group_name']; gs=methods['base']['values'].get(name)
  if str(g.get('pp')) not in ('0','0.0') or not positive(gs):continue
  c=sum((np.nan_to_num(a['c'],nan=0) for a in alloc if a['group']==name),np.zeros(70))
  for method in ('TE','GE'):
   s=methods[method]['values'].get(name)
   GROUPS.append({'unit':uid,'parent':d['parent'],'group':name,'method':method,'TL':1+math.log10(gs),'s':s,'included':name not in d['review']['excluded_group_ids'],'tier':methods[method]['tier'],'catch_period':float(c.sum()),'catch_2019':float(c[-1])})
 for m in ('TE','GE'):
  z=methods[m];AUDIT.append({'unit':uid,'model_id':d['model_id'],'method':m,'tier':z['tier'],'diagnostic':z['diagnostics'].get('status'),'annual_status':z['annual_status'],'excluded_groups':'; '.join(d['review']['excluded_group_ids']),'registered':True,'selected':True,'years':'1950–2019'})
csvsave('coverage.csv',AUDIT);save('group_records.json',GROUPS)

def fit(rows,weight='parent_equal',multiplicity=None):
 parents=sorted({r['parent'] for r in rows}); X=[];Z=[];W=[];P=[]
 for p in parents:
  rr=[r for r in rows if r['parent']==p]; # canonical one row per ecological parent/group
  unique={}
  for r in rr:
   if r['group'] in unique:
    assert math.isclose(unique[r['group']]['s'],r['s'],rel_tol=1e-10)
   else:unique[r['group']]=dict(r)
  rr=list(unique.values());n=len(rr)
  for r in rr:
   w=1/n if weight=='parent_equal' else r['catch_period'] if weight=='catch' else r['catch_period']*r['s'] if weight=='ppr' else 1
   if w<=0:continue
   X.append(r['TL']);Z.append(math.log10(r['s']));W.append(w*(multiplicity or {}).get(p,1));P.append(p)
 x=np.array(X);y=np.array(Z);w=np.array(W);p=np.array(P);xc=x.copy();yc=y.copy();intercepts={}
 for k in parents:
  z=p==k
  if not z.any() or w[z].sum()==0:continue
  xc[z]-=np.average(x[z],weights=w[z]);yc[z]-=np.average(y[z],weights=w[z])
 den=np.dot(w,xc*xc)
 if den<=0:return None
 b=float(np.dot(w,xc*yc)/den)
 for k in parents:
  z=p==k
  if z.any() and w[z].sum()>0:intercepts[k]=float(np.average(y[z]-b*x[z],weights=w[z]))
 sse=np.dot(w,(yc-b*xc)**2);sst=np.dot(w,yc*yc)
 return {'slope':b,'intercepts':intercepts,'within_r2':float(1-sse/sst),'n_groups':len(x),'n_parents':len(intercepts),'weight':weight}

FITS={}; BOOTS={}; SENS=[]
for population in ('eligible','conditional'):
 for m in ('TE','GE'):
  rows=[r for r in GROUPS if r['method']==m and r['included'] and positive(r['s']) and (r['tier']=='eligible' or population=='conditional' and r['tier']=='provisional')]
  key=population+'_'+m; f=fit(rows);parents=sorted({r['parent'] for r in rows})
  boots=[]
  for i in range(1000):
   sample=rng.choice(parents,len(parents)); counts={p:int(sum(sample==p)) for p in parents}; fb=fit(rows,multiplicity=counts)
   if fb:boots.append(fb['slope'])
  loo=[{'omitted_parent':p,**fit([r for r in rows if r['parent']!=p])} for p in parents]
  f.update({'population':population,'method':m,'parents':parents,'bootstrap_slope_p025_p975':np.quantile(boots,[.025,.975]).tolist(),'bootstrap_draws':len(boots),'leave_one_parent_out':loo})
  FITS[key]=f;BOOTS[key]=np.array(boots)
  for weight in ('parent_equal','group_equal','catch','ppr'):
   SENS.append({'population':population,'method':m,'calibration':'review_included','weight':weight,**{k:v for k,v in fit(rows,weight).items() if k!='intercepts'}})
  allrows=[r for r in GROUPS if r['method']==m and positive(r['s']) and (r['tier']=='eligible' or population=='conditional' and r['tier']=='provisional')]
  SENS.append({'population':population,'method':m,'calibration':'all_consumers','weight':'parent_equal',**{k:v for k,v in fit(allrows).items() if k!='intercepts'}})
save('fits.json',FITS);csvsave('calibration_sensitivity.csv',SENS)
ANNUAL=[]; DECOMP=[]; TOTALS=[]; UNCERTAINTY=[]
def permitted(d,m,pop):return d['methods'][m]['tier']=='eligible' or pop=='conditional' and d['methods'][m]['tier']=='provisional'
def sumproduct(aa,co):
 if not aa:return np.full(70,np.nan)
 c=np.array([a['c'] for a in aa]);v=np.array(co)[:,None]
 return np.sum(c*v,axis=0)/9
def calc(aa,m,b):return sumproduct(aa,[a[m]*10**(b*(a['TL']-a['T'])) for a in aa])
for pop in ('eligible','conditional'):
 for m in ('TE','GE'):
  key=pop+'_'+m;b=FITS[key]['slope']
  for d in D:
   uid=d['unit'];allowed=permitted(d,m,pop);aa=ALLOCS[uid]
   target=np.sum([a['c'] for a in aa],axis=0) if aa else np.zeros(70)
   total=np.sum([arr(c['values']) for c in d['catch'] if c['basis']=='catch'],axis=0)
   for support in ('method_support','cross_method_common'):
    rr=[a for a in aa if a['TL'] is not None and a['T'] is not None and positive(a[m]) and (support=='method_support' or positive(a['TE']) and positive(a['GE']) and permitted(d,'TE',pop) and permitted(d,'GE',pop))] if allowed else []
    cover=np.sum([a['c'] for a in rr],axis=0) if rr else np.zeros(70)
    pred=calc(rr,m,b); base=sumproduct(rr,[a[m] for a in rr]);chain=sumproduct(rr,[a['taxon_s'] for a in rr]);classic=sumproduct(rr,[a['G'] for a in rr]);te=sumproduct(rr,[a['TE'] for a in rr]) if permitted(d,'TE',pop) and all(finite(a['TE']) for a in rr) else np.full(70,np.nan)
    native=[a for a in aa if finite(a[m])] if allowed else []
    nativebase=sumproduct(native,[a[m] for a in native])
    for j,y in enumerate(Y):
     complete=allowed and bool(rr) and np.isfinite(target[j]) and abs(target[j]-cover[j])<=1e-7*max(1,target[j])
     ANNUAL.append({'population':pop,'accounting':m,'support':support,'unit':uid,'year':int(y),'tier':d['methods'][m]['tier'],'total_catch_t':nullable(total[j]),'review_included_mapped_catch_t':nullable(target[j]),'supported_catch_t':nullable(cover[j]),'method1_tC':nullable(pred[j]),'uncorrected_tC':nullable(base[j]),'standard_TE_tC':nullable(te[j]),'taxon_chain_tC':nullable(chain[j]),'grouped_base_tC':nullable(classic[j]),'native_uncorrected_tC':nullable(nativebase[j]),'complete_review_included_mapping':bool(complete),'complete_method1_tC':nullable(pred[j]) if complete else None})
    if support=='method_support' and allowed:
     for name in sorted({a['group'] for a in rr}):
      gg=[a for a in rr if a['group']==name];c=np.array([a['c'] for a in gg]);C=c.sum(axis=0);tl=np.array([a['TL'] for a in gg]);T=gg[0]['T'];ss=gg[0][m]
      for j,y in enumerate(Y):
       if not finite(float(C[j])) or C[j]<=0:continue
       w=c[:,j]/C[j];mu=float(w@tl);shift=10**(b*(mu-T));J=float(w@10**(b*(tl-mu)));factor=float(w@10**(b*(tl-T)));assert math.isclose(shift*J,factor,rel_tol=1e-11) and J>=1-1e-12
       N=C[j]*ss/9
       DECOMP.append({'population':pop,'accounting':m,'unit':uid,'group':name,'year':int(y),'catch_t':float(C[j]),'group_TL':T,'taxon_mean_TL':mu,'slope':b,'mean_shift':shift,'Jensen_spread':J,'factor':factor,'baseline_tC':float(N),'method1_tC':float(N*factor),'shift_only_tC':float(N*shift),'network_contribution_weight':nullable(N/base[j])})
  # LME-only sums: disjoint LME reporting units; no EEZ/high-seas overlap mixed in.
  for support in ('method_support','cross_method_common'):
   for j,y in enumerate(Y):
    rr=[r for r in ANNUAL if r['population']==pop and r['accounting']==m and r['support']==support and r['year']==y and r['unit'] in DOMAIN and r['method1_tC'] is not None]
    cols=['method1_tC','uncorrected_tC','standard_TE_tC','taxon_chain_tC','grouped_base_tC','supported_catch_t','review_included_mapped_catch_t']
    TOTALS.append({'population':pop,'accounting':m,'support':support,'year':int(y),'domain':'conservative non-overlapping LME subset','n_pairs':len(rr),'units':';'.join(r['unit'] for r in rr),'full_16_pair_total_tC':None,**{c:sum(r[c] for r in rr) if rr and all(r[c] is not None for r in rr) else None for c in cols}})
   # Bootstrap draws propagated through actual taxon sums, not endpoint transformations.
   ds=[d for d in D if d['unit'] in DOMAIN and permitted(d,m,pop) and (support=='method_support' or permitted(d,'TE',pop) and permitted(d,'GE',pop))]
   bb=BOOTS[key]; draw=np.zeros((len(bb),70))
   for d in ds:
    rr=[a for a in ALLOCS[d['unit']] if a['TL'] is not None and a['T'] is not None and positive(a[m]) and (support=='method_support' or positive(a['TE']) and positive(a['GE']))]
    if rr:
     cost=np.array([a[m] for a in rr]);delta=np.array([a['TL']-a['T'] for a in rr]);c=np.array([a['c'] for a in rr]);draw+=(10**(bb[:,None]*delta[None,:])*cost[None,:])@c/9
   lo,hi=np.quantile(draw,[.025,.975],axis=0)
   for j,y in enumerate(Y):UNCERTAINTY.append({'population':pop,'accounting':m,'support':support,'year':int(y),'p025_tC':nullable(lo[j]),'p975_tC':nullable(hi[j]),'meaning':'conditional parent-resampling calibration interval; fixed coefficients, catch, mapping and transport assumption'})
csvsave('annual_regions.csv',ANNUAL);csvsave('annual_LME_totals.csv',TOTALS);csvsave('annual_decomposition.csv',DECOMP);csvsave('annual_calibration_intervals.csv',UNCERTAINTY)
save('summary.json',{'years':[1950,2019],'registered_pairs':16,'ecological_parents':14,'fits':FITS,'coverage':AUDIT,'totals_2019':[r for r in TOTALS if r['year']==2019],'full_16_pair_totals_available':False,'nonoverlap_rule':'Conservative geometry-screened LME subset from inputs/combined_domain.json; no HS/EEZ or overlapping LME is added','seed':20261115,'bootstrap_draws':1000})
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold'})
colors=plt.get_cmap('tab20').colors
def export(fig,name):
 for ext in ('png','svg'):fig.savefig(O/(name+'.'+ext),dpi=170,bbox_inches='tight',facecolor='white')
 plt.close(fig)
for pop in ('eligible','conditional'):
 fig,axes=plt.subplots(1,2,figsize=(13,5.5),layout='constrained')
 for ax,m in zip(axes,('TE','GE')):
  f=FITS[pop+'_'+m]
  for k,p in enumerate(f['parents']):
   rr=list({r['group']:r for r in GROUPS if r['parent']==p and r['method']==m and r['included'] and positive(r['s'])}.values()); xx=[r['TL'] for r in rr]; yy=[r['s'] for r in rr]
   ax.scatter(xx,yy,s=15,alpha=.6,color=colors[k]);xs=np.array([min(xx),max(xx)]);ax.plot(xs,10**(f['intercepts'][p]+f['slope']*xs),color=colors[k],lw=1.2,label=rr[0]['unit'])
  ax.set(yscale='log',xlabel='Operative group trophic level',ylabel='Saved SPPR · all basal sources',title=f"{m}: b={f['slope']:.3f}, within R²={f['within_r2']:.2f}");ax.legend(fontsize=7,ncol=2,frameon=False);ax.grid(alpha=.15)
 fig.suptitle(f'Independent ecosystem-intercept fits · {pop} population',fontsize=15);export(fig,'fit_'+pop)
 fig,axes=plt.subplots(1,2,figsize=(13,5),layout='constrained')
 for ax,m in zip(axes,('TE','GE')):
  rr=[r for r in TOTALS if r['population']==pop and r['accounting']==m and r['support']=='cross_method_common'];uu=[r for r in UNCERTAINTY if r['population']==pop and r['accounting']==m and r['support']=='cross_method_common']
  for col,label,colr in [('method1_tC','Method 1','#006d77'),('uncorrected_tC',m+' uncorrected','#d18429'),('standard_TE_tC','Standard TE','#9d4269'),('taxon_chain_tC','Taxon trophic chain','#3168a0'),('grouped_base_tC','Grouped base (10%)','#69736d')]:
   if m=='TE' and col=='standard_TE_tC':continue
   ax.plot(Y,[r[col]/1e9 if r[col] is not None else np.nan for r in rr],label=label,color=colr,lw=1.7)
  ax.fill_between(Y,[r['p025_tC']/1e9 for r in uu],[r['p975_tC']/1e9 for r in uu],alpha=.13,color='#006d77',label='Parent-resampling calibration interval')
  ax.set(title=m+' · shared TE/GE catch support',xlabel='Catch year',ylabel='PPR · billion tC per year');ax.grid(alpha=.15);ax.legend(fontsize=8,frameon=False)
 fig.suptitle(f'Non-overlapping LME subset · {pop} population · not full 16-pair coverage',fontsize=13);export(fig,'annual_'+pop)
for m in ('TE','GE'):
 fig,axes=plt.subplots(4,4,figsize=(17,13),layout='constrained')
 for ax,d in zip(axes.flat,D):
  rr=[r for r in ANNUAL if r['population']=='conditional' and r['accounting']==m and r['support']=='method_support' and r['unit']==d['unit']]
  ax.set_title(d['unit']+' · '+d['methods'][m]['tier'],fontsize=10)
  if all(r['method1_tC'] is None for r in rr):ax.text(.5,.5,'Restricted / unavailable\nNo Method 1 estimate',ha='center',va='center',transform=ax.transAxes,color='#a54239')
  else:
   for col,label,colr in [('method1_tC','Method 1','#006d77'),('uncorrected_tC',m+' baseline','#d18429'),('standard_TE_tC','Standard TE','#9d4269'),('taxon_chain_tC','Taxon chain','#3168a0'),('grouped_base_tC','Grouped base','#69736d')]:
    if m=='TE' and col=='standard_TE_tC':continue
    ax.plot(Y,[r[col]/1e6 if r[col] is not None else np.nan for r in rr],label=label,color=colr,lw=1.1)
  ax.grid(alpha=.15);ax.set_ylabel('million tC / year',fontsize=8)
 handles,labels=next((ax.get_legend_handles_labels() for ax in axes.flat if ax.get_legend_handles_labels()[0]));fig.legend(handles,labels,loc='outside lower center',ncol=5)
 fig.suptitle(m+' · all 16 registered applications · conditional allowed support',fontsize=16);export(fig,'regions_'+m)
save('verification.json',{'catch_equals_landings_plus_discards':True,'allocation_weights_preserved':True,'mean_shift_times_Jensen_equals_direct_transport':True,'Jensen_at_least_one':True,'annual_rows':len(ANNUAL),'decomposition_rows':len(DECOMP),'solver_calls':0,'bootstrap_seed':20261115,'python':sys.version,'numpy':np.__version__})
print(json.dumps({k:{q:f[q] for q in ('slope','n_groups','n_parents','bootstrap_slope_p025_p975')} for k,f in FITS.items()},indent=2))
