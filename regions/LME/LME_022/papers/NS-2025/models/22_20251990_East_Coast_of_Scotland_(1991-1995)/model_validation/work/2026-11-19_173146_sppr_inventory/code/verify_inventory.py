"""Verify the review package without changing or executing production calculations."""
import csv
import json
import math
import os
from pathlib import Path

from inventory import MODEL, ROOT, RUN, PRIMARY, read, ref, sha, protected, write
from summarize import full_result

def rel(path):
    return Path(os.path.relpath(path,RUN)).as_posix()

def entry(path,role):
    return {'role':role,'path':rel(path),'sha256':sha(path),'availability':'present'}

def verify():
    plan=read(RUN/'inputs/execution.json')
    result=read(RUN/'outputs/inventory.json')
    protected(plan['pins'])
    assert result['status']=='awaiting publication confirmation'
    assert result['method_count']==22
    assert [m['method'] for m in result['methods']]==plan['keys']
    with (RUN/'outputs/methods_2019.csv').open(encoding='utf-8',newline='') as stream:
        summary={r['method']:r for r in csv.DictReader(stream)}
    assert set(summary)==set(plan['keys'])
    with (RUN/'outputs/annual_ppr.csv').open(encoding='utf-8',newline='') as stream:
        annual=list(csv.DictReader(stream))
    annual_keys={(r['method'],r['scope'],r['catch_basis'],r['year']) for r in annual}
    assert len(annual_keys)==len(annual)==22*3*3*70
    with (RUN/'outputs/group_sppr.csv').open(encoding='utf-8',newline='') as stream:
        scoped=list(csv.DictReader(stream))
    known_groups={r['group'] for r in scoped if r['method']=='new_TE_EEfix'}
    assert len(known_groups)==26 and {r['group'] for r in scoped}==known_groups
    assert len({(r['method'],r['scope'],r['group']) for r in scoped})==len(scoped)
    fixed=read(RUN/'outputs/fixed_10_2019.json')
    assert math.isclose(float(summary['SPPR_1995_TE0.1']['ppr_tC_yr']),fixed['ppr_tC_yr'],abs_tol=1e-6)
    assert summary['SPPR_1995_TE0.1']['status'].startswith('provisional:')
    assert math.isclose(float(summary['new_TE_EEfix']['ppr_tC_yr']),43579053.90723371,abs_tol=.01)
    assert all((not r['ppr_tC_yr']) or (r['status'].startswith('provisional:') and float(r['ppr_tC_yr'])>=0)
               for r in annual)
    for row in annual:
        if row['ppr_pct_npp']:
            assert math.isclose(float(row['ppr_pct_npp']),
                                100*float(row['ppr_tC_yr'])/float(row['npp_tC_yr']),rel_tol=1e-12)
    pinned_roles=[(ROOT/path,f'pinned_input_{i}') for i,path in enumerate(plan['pins'],1)]
    artifacts=[entry(path,role) for path,role in pinned_roles]
    for path, role in ((RUN/'inputs/execution.json','execution_settings'),
                       (RUN/'inputs/completed_runtime_replay.json.gz','completed_runtime'),
                       (RUN/'outputs/inventory.json','method_inventory'),
                       (RUN/'outputs/methods_2019.csv','review_table'),
                       (RUN/'outputs/group_sppr.csv','group_coefficients'),
                       (RUN/'outputs/annual_ppr.csv','annual_preview'),
                       (RUN/'code/inventory.py','execution_entrypoint'),
                       (RUN/'code/summarize.py','arithmetic_entrypoint'),
                       (Path(__file__),'verification_entrypoint')):
        artifacts.append(entry(path,role))
    executed=0
    for method in result['methods']:
        key=method['method']
        if key in plan['retained']:
            evidence=MODEL/plan['retained'][key]['evidence']['relative_path']
            assert sha(evidence)==plan['retained'][key]['evidence']['sha256']
        else:
            evidence=RUN/method['evidence']
            data=full_result(evidence)
            constructor=data['constructor_evidence']
            constructor_path=evidence.parent/constructor['path']
            assert sha(constructor_path)==constructor['sha256']
            assert full_result(constructor_path)['constructor_outcome']['status']=='ready'
            if data['status']=='ok':
                assert all(set(values)==known_groups for values in data['scopes'].values())
                assert data['reconciliation']['scope_sums_verified']
                if data['source_matrix']:
                    assert data['reconciliation']['source_matrix_masks_verified']
            if key.startswith('MC_') and data['status']=='ok':
                mc=data['mc_diagnostics']; n=mc['n_samples']
                assert n==100 and mc['n_accepted']+mc['n_rejected_negative']+mc['n_rejected_diverged']==n
                assert data['rng_before'] is not None
                assert bool(summary[key]['ppr_tC_yr'])==(mc['n_accepted']/n>=0.8 and data['annual_status']['all']=='ok')
            artifacts.append(entry(constructor_path,'runtime_trace_'+key))
            executed+=1
        artifacts.append(entry(evidence,'method_'+key))
    assert executed==19
    required=list(dict.fromkeys(row['role'] for row in artifacts))
    document={'schema_version':1,'run_id':RUN.name,'region_id':'LME_022','model_id':MODEL.name,
              'variant_id':plan['variant_id'],'source_identity':ref(MODEL/'model.json'),
              'computational_input_identity':plan['flags']['audited_replay'],
              'methods':plan['keys'],'required_roles':required,'artifacts':artifacts,
              'reconciliation':{'full_canonical_inventory':True,'published_TE_baseline_reproduced':True,
                  'standalone_10_percent_result_reproduced':True,'annual_units_and_npp_ratios':True,
                  'group_and_method_keys_unique':True,'regional_result_inputs_unchanged':True},
              'publication_authorized':False}
    write(RUN/'evidence_index.json',document)
    print(f'Verified {len(summary)} methods, {len(scoped)} group coefficients and {len(annual)} annual preview rows.',flush=True)

if __name__=='__main__':
    verify()

