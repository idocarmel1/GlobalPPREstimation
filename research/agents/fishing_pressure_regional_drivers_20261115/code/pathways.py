"""Audit saved direct matrices; no Ecopath constructor or SPPR engine is executed.

Path-removal and fixed-basal boundary calculations are labeled algebraic sensitivities.
They do not rebalance ecosystems or replace reviewed coefficients.
"""
from analyze import *
import numpy as np

def array(frame):
    if frame.get('type') == 'series': frame = frame['frame']
    return np.array(frame['data'], dtype=float), list(map(int, frame['index'])), list(frame['columns'])

def main():
    evidence = read_json(OUT/'diagnostic_evidence.json')
    parameters = read_json(OUT/'group_parameters.json')
    contributions = read_json(OUT/'group_contributions.json')
    edge_rows=[]; basal_rows=[]; audits=[]; sensitivities=[]; local_diffs=[]; groupstates=[]
    for uid in IDS:
        ev=evidence[uid]; md=ROOT/ev['model']['source']; md=md.parent
        byname={g['id']:g for g in parameters if g['unit_id']==uid}
        matrices={}; names={}; runtime=None
        for method in [TE,GE]:
            r=next(r for r in ev['method_coverage'] if r['method']==method)
            path=md/'results/diagnostics'/r['evidence']; raw=read_json(path)
            used=[path]
            if uid=='LME_022':
                path=md/raw['source']['relative_path'];raw=read_json(path);used.append(path)
                ret=raw['return'];runtime=raw['runtime_after']; names={int(g['id']):g['name'] for g in raw['groups']}
                Sraw,Araw=ret['items'][1:3]
            elif uid=='LME_003':
                Sraw,Araw=raw['items'][1:3]
                rpath=md/'results/diagnostics/ee_floor_review_20261114/outputs/effective_state.json.gz'
                runtime=read_json(rpath);used.append(rpath)
                nm=runtime['seq2name']
                names={int(k):v for k,v in (nm['items'] if 'items' in nm else nm.items())}
            else:
                Sraw=raw['direct_matrices']['SPPR'];Araw=raw['direct_matrices']['A']
                w=openpyxl.load_workbook(md/'sppr_source.xlsx',read_only=True,data_only=True)
                states=sheet_records(w,'groups_df');w.close()
                names={int(g['seq']):g['group_name'] for g in states}
                runtime=read_json(md/'results/diagnostics/validation_20261114/runtime_before_methods.json')
            S,si,scols=array(Sraw); A,ai,acols=array(Araw);acols=list(map(int,acols));scols=list(map(int,scols))
            assert ai==si and acols==si
            total=S.sum(axis=1); n=len(si);lookup={names[g]:i for i,g in enumerate(si)}
            boundary=[i for i,g in enumerate(si) if g in scols];cons=[i for i in range(n) if i not in boundary]
            residual=A@total-total
            rel=max(abs(total[i]-byname[names[si[i]]][method])/max(1,abs(total[i])) for i in range(n))
            assert rel<1e-11,(uid,method,rel)
            maxres=max(abs(residual[cons]));assert maxres<1e-6
            audit={'unit_id':uid,'method':method,'saved_sum_relative_error':rel,'equation_max_abs_residual':float(maxres),
                   'files':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in used],
                   'consumer_spectral_radius':float(max(abs(np.linalg.eigvals(A[np.ix_(cons,cons)]))))}
            audits.append(audit)
            for i,seq in enumerate(si):
                name=names[seq];g=byname[name]
                for k,src in enumerate(scols):
                    basal_rows.append({'unit_id':uid,'method':method,'group':name,'source':names[src],
                                       'sppr_component':float(S[i,k]),'fraction_of_group_sppr':float(S[i,k]/total[i]) if total[i] else 0})
                if i in boundary: continue
                efficiency=g['te'] if method==TE else g['ge']
                for j,preyseq in enumerate(si):
                    if not A[i,j]:continue
                    val=A[i,j]*total[j]
                    edge_rows.append({'unit_id':uid,'method':method,'consumer':name,'prey':names[preyseq],
                                      'diet_fraction_recovered':float(A[i,j]*efficiency),'inverse_efficiency':1/efficiency,
                                      'A_edge':float(A[i,j]),'prey_sppr':float(total[j]),'coefficient_contribution':float(val),
                                      'fraction_of_consumer_sppr':float(val/total[i]),'prey_excluded_from_catch':bool(byname[names[preyseq]]['excluded'])})
            matrices[method]=(A,total,si,cons,boundary,lookup)
            # Conditional path accounting: retained basal coefficients stay fixed.
            # This retains all paths that avoid excluded consumers. No diet renormalization.
            eligible=[i for i in cons if not byname[names[si[i]]]['excluded']]
            clean=total.copy();clean[cons]=0
            clean[eligible]=np.linalg.solve(np.eye(len(eligible))-A[np.ix_(eligible,eligible)], A[np.ix_(eligible,boundary)]@total[boundary])
            assert np.all(total-clean>=-1e-6)
            for period in ['1988-1991','2002-2005','2015-2018']:
                cr=[r for r in contributions if r['unit_id']==uid and r['period']==period and r['comparison']==TE+'_minus_'+BASE]
                full=sum(r['allocated_catch_t']*total[lookup[r['group']]]/9 for r in cr)
                avoid=sum(r['allocated_catch_t']*clean[lookup[r['group']]]/9 for r in cr)
                sensitivities.append({'unit_id':uid,'period':period,'method':method,'scenario':'paths_avoiding_excluded_consumers_fixed_basal',
                                      'retained_ppr_tC_unrounded':float(full),'sensitivity_ppr_tC':float(avoid),'difference_tC':float(full-avoid),
                                      'fraction_through_excluded_consumers':float((full-avoid)/full)})
            # All consumer row efficiencies set to 0.1, retaining the actual full diet
            # graph and basal boundary. This isolates efficiency effects conditionally.
            equal=A.copy()
            for i in cons:
                g=byname[names[si[i]]];eff=g['te'] if method==TE else g['ge'];equal[i,:]*=eff/0.1
            rho=float(max(abs(np.linalg.eigvals(equal[np.ix_(cons,cons)]))))
            if rho<1:
                eqtotal=total.copy();eqtotal[cons]=np.linalg.solve(np.eye(len(cons))-equal[np.ix_(cons,cons)],equal[np.ix_(cons,boundary)]@total[boundary])
            else:eqtotal=None
            # Save coefficient/path projections, including near-singular self-feeding.
            for i in cons:
                name=names[si[i]];g=byname[name]
                groupstates.append({'unit_id':uid,'method':method,'group':name,'retained_sppr':float(total[i]),
                                    'self_A':float(A[i,i]),'self_feedback_multiplier':float(1/(1-A[i,i])),
                                    'external_prey_input':float(total[i]*(1-A[i,i])),
                                    'avoid_excluded_sppr_fixed_basal':float(clean[i]),
                                    'equal_0_1_efficiency_sppr_fixed_basal':float(eqtotal[i]) if eqtotal is not None else None,
                                    'equal_0_1_consumer_rho':rho})
            for period in ['1988-1991','2002-2005','2015-2018']:
                cr=[r for r in contributions if r['unit_id']==uid and r['period']==period and r['comparison']==TE+'_minus_'+BASE]
                for k,src in enumerate(scols):
                    sensitivities.append({'unit_id':uid,'period':period,'method':method,'scenario':'saved_basal_source_component',
                                          'source':names[src], 'ppr_tC':float(sum(r['allocated_catch_t']*S[lookup[r['group']],k]/9 for r in cr))})
        # Exact row identity TE-GE: own efficiency factor and inherited prey coefficients.
        At,st,si,cons,boundary,lookup=matrices[TE];Ag,sg,*_=matrices[GE]
        for i in cons:
            name=names[si[i]]
            own=float(((At[i,:]-Ag[i,:])*sg).sum());prey=float((At[i,:]*(st-sg)).sum())
            assert math.isclose(own+prey,float(st[i]-sg[i]),abs_tol=1e-6,rel_tol=1e-10)
            local_diffs.append({'unit_id':uid,'group':name,'TE_minus_GE':float(st[i]-sg[i]),
                                'own_efficiency_term_at_GE_prey':own,'prey_coefficient_term_at_TE_efficiency':prey,
                                'note':'Exact local row identity, not independent causal interventions; self and food-web feedback remain in prey term.'})
        save(uid+'_runtime_keys',list(runtime))
    for name,rows in [('diet_pathways',edge_rows),('basal_source_coefficients',basal_rows),('matrix_audit',audits),
                      ('conditional_path_accounting',sensitivities),('group_feedback',groupstates),('local_TE_GE_identity',local_diffs)]:
        save(name,rows)
        if name!='matrix_audit':csvout(name,rows)
    for uid,consumer in [('LME_003','Sharks'),('LME_003','Albacore'),('LME_038','Lg. dem. pred (A)'),('LME_022','Mackerel'),('LME_022','AduCod')]:
        print('\n',uid,consumer)
        for r in sorted([r for r in edge_rows if r['unit_id']==uid and r['consumer']==consumer and r['method']==TE],key=lambda r:r['coefficient_contribution'],reverse=True)[:8]:
            print(r['prey'],round(r['diet_fraction_recovered'],6),round(r['prey_sppr'],4),round(100*r['fraction_of_consumer_sppr'],3))
        print([r for r in groupstates if r['unit_id']==uid and r['group']==consumer and r['method']==TE])
    print('SENSITIVITIES', [r for r in sensitivities if r['scenario'].startswith('paths_') and r['period']=='2015-2018'])

if __name__=='__main__': main()
