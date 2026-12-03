"""Study-only restoration of authenticated, completed historical state.

No loader/default/floor/balance method is called. Current ModelData is imported
only to satisfy the historical module import, never instantiated. Exact TE
coefficient reconciliation is a separate mandatory gate in run_experiments.py.
"""
from inventory import *
import gzip
from tools.scientific_helpers.sppr.audited_runtime import decode_lossless,_validate_state
from tools.scientific_helpers.sppr.method_coverage import _isolated_module,ENGINE
def restore(r):
 p=ROOT/r['model_path'];home=p.parent;m=json.loads((home/'results/result_manifest.json').read_text(encoding='utf-8'));flags=m['effective_flags']
 if r['unit_id']=='LME_049':
  ref=flags['runtime_initialization']['initial_runtime'];rp=home/ref['path'];expected=ref['sha256'];ep=home/flags['engine_sources']['PPRCalculator.py'];eh=flags['engine_source_hashes']['PPRCalculator.py'];payload=json.loads(gzip.decompress(rp.read_bytes()))
 else:
  ref=m['method_coverage']['execution_evidence']['constructor_evidence'];rp=home/'results/diagnostics'/ref['path'];expected=ref['sha256'];eh=flags['calculation_engine_sha256'];ep=home/'results/diagnostics/ee_floor/executed_code'/eh/'PPRCalculator.py';data=json.loads(gzip.decompress(rp.read_bytes()));payload=data['constructor_outcome']['runtime']
 assert sha(rp)==expected and sha(ep)==eh and sha(p)==r['model_sha256']
 if payload.get('type')=='dict':payload={**payload,'items':[[k,v] for k,v in payload['items'] if k not in ['_model','balanced_model','n_balance_runs','is_balanced','detritus_resolution_info']]}
 state=_validate_state(decode_lossless(payload));sys.path.insert(0,str(ENGINE))
 # utils bytes are identical to the registered historical implementation.
 utils_path=ENGINE/'utils.py';assert sha(utils_path)==flags['engine_source_hashes']['utils.py']
 mod=_isolated_module(ep,'method3_retained_'+r['unit_id'],{});c=mod.PPRCalculator.__new__(mod.PPRCalculator);c.__dict__.update(state);c.n_groups=len(c._groups_df)
 evidence={'runtime_path':rp.relative_to(ROOT).as_posix(),'runtime_sha256':expected,'calculator_path':ep.relative_to(ROOT).as_posix(),'calculator_sha256':eh,'utils_sha256':sha(utils_path),'no_initialization_arithmetic':True,'canonical_model_sha256':sha(p),'ModelData_imported_but_not_instantiated_sha256':sha(ENGINE/'ModelData.py')}
 dump(STUDY/'evidence'/r['unit_id']/'completed_state_replay.json',evidence)
 return c,evidence,['Study-only authenticated historical state restoration; generic adapter failure retained separately.']
