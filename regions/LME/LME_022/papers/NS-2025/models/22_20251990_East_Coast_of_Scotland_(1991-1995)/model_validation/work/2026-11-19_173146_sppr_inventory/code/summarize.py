"""Review-package arithmetic using the existing Scotland mapping and review exclusions."""
from collections import defaultdict
import argparse
import csv
import gzip
import json
import math
from zipfile import ZipFile

from inventory import RUN, ROOT, REGIONAL, MODEL, read, write, protected
from tools.project_core.validation.researcher_review import approved_review, table_rows
from tools.project_core.workbooks.workbooks import YEARS, read_book, records

SCOPES = ('all','inner','PP')
BASES = ('catch','landings','discards')
PREVIEW = 'provisional: Scotland spatial transfer and partial mapping'

def full_result(path):
    return json.loads(gzip.decompress(path.read_bytes()))

def numerical(value):
    return isinstance(value,(int,float)) and not isinstance(value,bool) and math.isfinite(value)

def csv_save(path, names, rows):
    with path.open('w',encoding='utf-8',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=names)
        writer.writeheader()
        writer.writerows(rows)

def gather(book, proposal):
    with ZipFile(ROOT/'Project.xlsx') as archive:
        _,_,_,data=table_rows(archive,'Models & coverage','Models')
    [metadata]=[row for _,row in data if row['unit_id']=='LME_022' and row['model_id']==MODEL.name]
    review=approved_review(ROOT,metadata,book)
    assert review['status']=='Validated by researcher'
    excluded=set(review['excluded_group_ids'])
    assert excluded=={'Seabirds','Seals','Cetaceans'}
    matches=defaultdict(list)
    for r in records(book,'PPR','Matching'):
        assert r['model_id']==proposal['model_id']
        if r['group']:
            matches[r['taxon']].append((r['group'],r['weight']))
    assert all(abs(math.fsum(w for _,w in rows)-1)<1e-9 for rows in matches.values())
    catch={basis:{} for basis in BASES}
    for r in records(book,'Catch','Catch'):
        catch[r['catch_basis']][r['taxon']]=[r[year] for year in YEARS]
    [npp]=[r for r in records(book,'NPP','NPP') if r['method']=='ens_median_tC_yr']
    return excluded,matches,catch,npp

def project_status(outcome, scope):
    state=outcome['annual_status'].get(scope,'unavailable: no scope')
    grade=outcome.get('grade')
    if state=='ok':
        return PREVIEW+(f'; {grade}' if grade else '')
    return state

def metric(outcome,scope,basis,year,excluded,matches,catch,npp):
    status=project_status(outcome,scope)
    denominator=npp[year]
    result={'scope':scope,'catch_basis':basis,'year':year,'status':status,
            'ppr_tC_yr':None,'npp_tC_yr':denominator,'ppr_pct_npp':None,
            'eligible_catch_tonnes':None,'covered_catch_tonnes':None,'catch_coverage_pct':None,
            'catch_weighted_sppr':None}
    if not status.startswith('provisional:'):
        return result
    group_coeff=outcome['scopes'][scope]
    ppr=[];support=[];included=[]
    ordered_catch=catch[basis]
    for taxon, amounts in ordered_catch.items():
        amount=amounts[year-YEARS[0]]
        if not numerical(amount):
            result['status']='unavailable: missing catch'
            return result
        allocation=matches.get(taxon,[])
        if not allocation:
            continue
        retained=[(group,weight) for group,weight in allocation if group not in excluded]
        fraction=math.fsum(weight for _,weight in retained)
        included.append(amount*fraction)
        # A group filter does not recover an unsupported full taxon coefficient.
        if fraction==0 or not all(numerical(group_coeff.get(group)) for group,_ in allocation):
            continue
        weighted=math.fsum(weight*group_coeff[group] for group,weight in retained)
        # Match the generated map's six-decimal rounding of each taxon coefficient.
        rounded=math.floor(weighted*1_000_000+0.5)/1_000_000
        ppr.append(amount*rounded)
        support.append(amount*fraction)
    wet=math.fsum(ppr)
    covered=math.fsum(support)
    total=math.fsum(included)
    result['eligible_catch_tonnes']=total
    result['covered_catch_tonnes']=covered
    result['catch_coverage_pct']=100*covered/total if total>0 else None
    if covered<=0:
        result['status']='unavailable: no supported catch'
        return result
    result['ppr_tC_yr']=wet/9
    result['ppr_pct_npp']=100*result['ppr_tC_yr']/denominator if numerical(denominator) and denominator>0 else None
    result['catch_weighted_sppr']=wet/covered
    return result

def outcomes_for_review(plan, fixed_only):
    outcomes=dict(plan['retained'])
    for key in plan['keys']:
        if key in outcomes or (fixed_only and key!='SPPR_1995_TE0.1'):
            continue
        paths=list((RUN/'outputs').glob(f'*/{key}.json.gz'))
        assert len(paths)==1,key
        path=paths[0]
        ran=full_result(path)
        assert ran['identity']['model_sha256']==plan['flags']['audited_replay']['model_sha256']
        assert ran['identity']['engine_hashes']==plan['engine']
        diag=ran.get('diagnostics') or {}
        ran['grade']=diag.get('status') if isinstance(diag,dict) else None
        ran['evidence_path']=path.relative_to(RUN).as_posix()
        outcomes[key]=ran
    return outcomes

def summarize(fixed_only):
    plan=read(RUN/'inputs/execution.json')
    protected(plan['pins'])
    book=read_book(REGIONAL,sheets=['Overview','Selected model groups','PPR','Catch','NPP'])
    excluded,matches,catch,npp=gather(book,plan)
    outcomes=outcomes_for_review(plan,fixed_only)
    baseline=metric(outcomes['new_TE_EEfix'],'all','catch',2019,excluded,matches,catch,npp)
    assert math.isclose(baseline['ppr_tC_yr'],43579053.90723371,abs_tol=0.01)
    assert math.isclose(baseline['covered_catch_tonnes'],2717197.2863294226,abs_tol=0.01)
    if fixed_only:
        key='SPPR_1995_TE0.1'
        result=metric(outcomes[key],'all','catch',2019,excluded,matches,catch,npp)
        assert numerical(result['ppr_tC_yr'])
        write(RUN/'outputs/fixed_10_2019.json',result)
        print(json.dumps(result,ensure_ascii=False),flush=True)
        return
    annual=[];preview=[];coefficients=[];inventory=[]
    for key in plan['keys']:
        result=outcomes[key]
        for scope in SCOPES:
            for basis in BASES:
                for year in YEARS:
                    annual.append({'method':key,**metric(result,scope,basis,year,excluded,matches,catch,npp)})
        row=next(r for r in reversed(annual) if (r['method'],r['scope'],r['catch_basis'],r['year'])==(key,'all','catch',2019))
        mc=result.get('mc_diagnostics') or {}
        preview.append({'method':key,'execution':result.get('execution','new execution'),
                        'outcome':result['status'],'diagnostic_grade':result.get('grade'),
                        'mc_accepted':mc.get('n_accepted'),'mc_samples':mc.get('n_samples'),
                        'detail':result.get('reason'),'evidence':result.get('evidence_path',result.get('evidence',{}).get('relative_path')),
                        **{k:v for k,v in row.items() if k!='method'}})
        for scope in SCOPES:
            for group, value in result['scopes'][scope].items():
                coefficients.append({'method':key,'scope':scope,'group':group,'sppr':value,
                                     'status':project_status(result,scope),'default_display_excluded':group in excluded})
        inventory.append({'method':key,'outcome':result['status'],'grade':result.get('grade'),
                          'annual_status':{scope:project_status(result,scope) for scope in SCOPES},
                          'detail':result.get('reason'),'settings':result['settings'],
                          'evidence':result.get('evidence_path',result.get('evidence'))})
    protected(plan['pins'])
    csv_save(RUN/'outputs/methods_2019.csv',list(preview[0]),preview)
    csv_save(RUN/'outputs/group_sppr.csv',list(coefficients[0]),coefficients)
    csv_save(RUN/'outputs/annual_ppr.csv',list(annual[0]),annual)
    write(RUN/'outputs/inventory.json',{'status':'awaiting publication confirmation','model_id':MODEL.name,
          'variant_id':plan['variant_id'],'method_count':len(inventory),'default_display_exclusions':sorted(excluded),
          'verified_against_published_te_2019':baseline,'methods':inventory})
    for row in preview:
        print(row['method'],row['ppr_tC_yr'],row['ppr_pct_npp'],row['status'],row['detail'], flush=True)

if __name__=='__main__':
    args=argparse.ArgumentParser()
    args.add_argument('--fixed-only',action='store_true')
    summarize(args.parse_args().fixed_only)

