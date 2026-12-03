"""User-requested all-validated calibration. Diagnostic flags are annotations, not fit gates.

Uses frozen saved evidence; no parameter repair, solver or approval changes.
Each ecological parent appears once. Annual factors use each region's own allocations.
"""
from pathlib import Path
import json,csv,math,hashlib
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
S=Path(__file__).resolve().parents[1];R=S.parents[2];O=S/'results'
D=json.loads((S/'inputs/cohort_data.json').read_text(encoding='utf8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
H=json.loads((S/'inputs/source_hashes.json').read_text(encoding='utf8'))
assert all(sha(R/p)==h for p,h in H.items()),'Source changed; review before updating calibration'
def save(name,obj): (O/name).write_text(json.dumps(obj,indent=2,ensure_ascii=False,allow_nan=False),encoding='utf8')
def csvsave(name,rows):
 with (O/name).open('w',newline='',encoding='utf8') as fp:w=csv.DictWriter(fp,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def pos(v):return isinstance(v,(float,int)) and math.isfinite(v) and v>0
def num(v):return float(v) if np.isfinite(v) else None
groups={m:{} for m in ('TE','GE')};exclusions=[];pairs=[];alloc={}
for d in D:
 c={r['taxon']:np.array([np.nan if v is None else v for v in r['values']]) for r in d['catch'] if r['basis']=='catch'}
 a=[]
 for r in d['allocations']:
  if r['excluded']:continue
  t=d['taxa'].get(r['taxon'],{}).get('sppr');g=d['methods']['base']['values'].get(r['group'])
  a.append({'group':r['group'],'taxon':r['taxon'],'catch':c.get(r['taxon'],np.full(70,np.nan))*r['weight'],'delta':math.log10(t/g) if pos(t) and pos(g) else None,'G':g,'T':t,**{m:d['methods'][m]['values'].get(r['group']) for m in ('TE','GE')}})
 alloc[d['unit']]=a
 for m in ('TE','GE'):
  included=0
  for g in d['source_groups']:
   name=g['group_name']
   if str(g.get('pp')) not in ('0','0.0'):continue
   s=d['methods'][m]['values'].get(name);classic=d['methods']['base']['values'].get(name)
   reason='signed group exclusion' if name in d['review']['excluded_group_ids'] else 'missing/nonpositive SPPR' if not pos(s) else 'missing/nonpositive operative TL coefficient' if not pos(classic) else None
   if reason:exclusions.append({'unit':d['unit'],'method':m,'group':name,'reason':reason,'SPPR':s});continue
   included+=1;key=(d['parent'],name);x=1+math.log10(classic)
   if key in groups[m]:
    assert math.isclose(groups[m][key]['s'],s,rel_tol=1e-10) and math.isclose(groups[m][key]['TL'],x,rel_tol=1e-10)
    groups[m][key]['applications'].append(d['unit'])
   else:groups[m][key]={'parent':d['parent'],'group':name,'s':s,'TL':x,'applications':[d['unit']]}
  pairs.append({'unit':d['unit'],'method':m,'model_id':d['model_id'],'groups_used':included,'calibration_included':included>0,'saved_diagnostic':d['methods'][m]['diagnostics'].get('status'),'saved_annual_status':d['methods'][m]['annual_status'],'previous_gate':d['methods'][m]['tier']})
assert len(D)==16 and all(p['calibration_included'] for p in pairs)

def fit(rr,weight='parent_equal'):
 parents=sorted({r['parent'] for r in rr});xs=np.array([r['TL'] for r in rr]);ys=np.log10([r['s'] for r in rr]);ids=np.array([r['parent'] for r in rr]);w=np.ones(len(rr));xc=xs.copy();yc=ys.copy();parts=[]
 for p in parents:
  z=ids==p
  if weight=='parent_equal':w[z]/=z.sum()
  xc[z]-=np.average(xs[z],weights=w[z]);yc[z]-=np.average(ys[z],weights=w[z]);parts.append((float(np.dot(w[z],xc[z]*yc[z])),float(np.dot(w[z],xc[z]*xc[z]))))
 b=float(np.dot(w,xc*yc)/np.dot(w,xc*xc));intercepts={p:float(np.average(ys[ids==p]-b*xs[ids==p],weights=w[ids==p])) for p in parents}
 # Independent full design matrix solve verifies the within-parent implementation.
 X=np.column_stack([xs]+[(ids==p).astype(float) for p in parents]);beta=np.linalg.lstsq(X*np.sqrt(w[:,None]),ys*np.sqrt(w),rcond=None)[0]
 assert math.isclose(beta[0],b,rel_tol=1e-10)
 return {'slope':b,'multiplier_per_TL':10**b,'intercepts':intercepts,'within_r2':float(1-np.dot(w,(yc-b*xc)**2)/np.dot(w,yc*yc)),'parents':parents,'n_groups':len(rr),'n_parents':len(parents),'weight':weight},np.array(parts)

fits={};rng=np.random.default_rng(20261115);boots={}
for m in ('TE','GE'):
 rr=list(groups[m].values());f,parts=fit(rr);n=len(parts);assert n==14 and len(rr)==469
 ix=rng.integers(0,n,size=(1000,n));sums=parts[ix].sum(axis=1);bs=sums[:,0]/sums[:,1];boots[m]=bs
 f.update({'registered_pairs':16,'bootstrap_slope_p025_p975':np.quantile(bs,[.025,.975]).tolist(),'bootstrap_draws':1000,'leave_one_parent_out':[{'parent_omitted':p,'slope':float((parts[:,0].sum()-parts[k,0])/(parts[:,1].sum()-parts[k,1]))} for k,p in enumerate(f['parents'])],'group_equal_sensitivity':fit(rr,'group_equal')[0],'calibration_policy':'All registered validated parents; finite positive review-included consumer coefficients; original diagnostic and annual restrictions retained as annotations, not used to exclude parents from this user-authorized calibration.'})
 fits[m]=f
save('all_validated_fits.json',fits);save('all_validated_group_records.json',{m:list(g.values()) for m,g in groups.items()});csvsave('all_validated_pair_coverage.csv',pairs);csvsave('all_validated_group_exclusions.csv',exclusions)

annual=[];checked=0
for d in D:
 for m in ('TE','GE'):
  aa=alloc[d['unit']];rr=[a for a in aa if a['delta'] is not None and pos(a[m])];b=fits[m]['slope']
  C=np.array([a['catch'] for a in rr]);v=np.array([a[m] for a in rr]);delta=np.array([a['delta'] for a in rr]);baseline=C.T@v/9;transport=C.T@(v*10**(b*delta))/9;covered=C.sum(axis=0);target=np.array([a['catch'] for a in aa]).sum(axis=0)
  draws=(10**(boots[m][:,None]*delta[None,:])*v[None,:])@C/9
  lo,hi=np.quantile(draws,[.025,.975],axis=0)
  for j,y in enumerate(range(1950,2020)):
   direct=sum(a['catch'][j]*a[m]*10**(b*a['delta'])/9 for a in rr);assert math.isclose(direct,transport[j],rel_tol=1e-10,abs_tol=1e-6);checked+=1
   # Factors are ratios of network-PPR-weighted sums, not catch-mean TL corrections.
   factor=transport[j]/baseline[j] if baseline[j]>0 else np.nan
   annual.append({'unit':d['unit'],'accounting':m,'year':y,'slope':b,'factor':num(factor),'supported_catch_t':num(covered[j]),'review_included_mapped_catch_t':num(target[j]),'complete_review_included_mapping':bool(np.isclose(covered[j],target[j],rtol=1e-10,atol=1e-6)),'uncorrected_tC':num(baseline[j]),'transported_research_tC':num(transport[j]),'factor_calibration_p025':num(lo[j]/baseline[j]) if baseline[j]>0 else None,'factor_calibration_p975':num(hi[j]/baseline[j]) if baseline[j]>0 else None,'saved_diagnostic':d['methods'][m]['diagnostics'].get('status'),'saved_annual_status':d['methods'][m]['annual_status'],'interpretation':'User-requested all-validated calibration; diagnostic restrictions preserved; not renewed approval of absolute PPR'})
csvsave('all_validated_annual_factors.csv',annual)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,axes=plt.subplots(1,2,figsize=(13,5.7),layout='constrained');colors=plt.get_cmap('tab20').colors
for ax,m in zip(axes,('TE','GE')):
 f=fits[m]
 for k,p in enumerate(f['parents']):
  rr=[r for r in groups[m].values() if r['parent']==p];x=np.array([r['TL'] for r in rr]);y=[r['s'] for r in rr];label=rr[0]['applications'][0]+(' (3 applications)' if len(rr[0]['applications'])==3 else '')
  ax.scatter(x,y,s=14,alpha=.6,color=colors[k]);xx=np.array([min(x),max(x)]);ax.plot(xx,10**(f['intercepts'][p]+f['slope']*xx),color=colors[k],lw=1.2,label=label)
 ax.set(yscale='log',xlabel='Operative group trophic level',ylabel='Saved SPPR · all basal sources',title=f"{m}: b={f['slope']:.3f} · 14 parents · 469 groups");ax.legend(fontsize=6.7,ncol=2,frameon=False);ax.grid(alpha=.14)
fig.suptitle('All 16 validated applications · one observation per parent/group',fontsize=14)
for ext in ('png','svg'):fig.savefig(O/('fit_all_validated.'+ext),dpi=170,bbox_inches='tight')
plt.close(fig)
fig,axes=plt.subplots(4,4,figsize=(16,12),layout='constrained')
for ax,d in zip(axes.flat,D):
 for m,color in [('TE','#006d77'),('GE','#b86629')]:
  rr=[r for r in annual if r['unit']==d['unit'] and r['accounting']==m];ax.plot([r['year'] for r in rr],[r['factor'] for r in rr],label=m,color=color)
 ax.axhline(1,color='#888',lw=.7,ls=':');ax.set_title(d['unit'],fontsize=11);ax.set_ylabel('Method 1 / own baseline');ax.grid(alpha=.15)
fig.suptitle('Annual correction factors · all-validated calibration · original flags retained',fontsize=14);fig.legend(*axes.flat[0].get_legend_handles_labels(),loc='outside lower center',ncol=2)
for ext in ('png','svg'):fig.savefig(O/('factors_all_validated.'+ext),dpi=170,bbox_inches='tight')
plt.close(fig)
assert all(sha(R/p)==h for p,h in H.items())
save('all_validated_verification.json',{'status':'PASS','registered_pairs':16,'ecological_parents':14,'groups_per_accounting_method':{m:len(g) for m,g in groups.items()},'independent_design_matrix_fits':True,'annual_direct_sum_checks':checked,'source_hashes_rechecked':True,'no_diagnostic_flags_changed':True,'no_solver_calls':True,'bootstrap_seed':20261115,'bootstrap_draws':1000,'scope_authorization':'User follow-up: I want to use this validated data to estimate the factors','count_note':'Signed exclusions preserved. No additional consumer rows were excluded for nonpositive/missing coefficients in this dataset.'})
print(json.dumps({m:{k:f[k] for k in ['slope','multiplier_per_TL','bootstrap_slope_p025_p975','n_groups','n_parents']} for m,f in fits.items()},indent=2))
