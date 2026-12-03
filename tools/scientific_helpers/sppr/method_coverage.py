"""Run the canonical SPPR inventory without changing audited model inputs.

The exporter registry defines the method names. This adapter retains full engine
returns and model-specific loading/detritus settings rather than adopting the
exporter's stock loader or discarding source matrices. It never writes workbooks.
"""
from __future__ import annotations

import copy
import ast
import builtins
from datetime import datetime, timezone
import gzip
import hashlib
import inspect
import importlib.util
import json
import math
import multiprocessing as mp
from pathlib import Path
import platform
import sys
import time
import traceback
import warnings

import numpy as np
import pandas as pd


ENGINE = Path(__file__).resolve().parents[2] / 'scientific_code' / 'PPREstimation'
# A long-lived process executes this imported revision even if disk changes.
ADAPTER_SOURCE_SHA256 = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
SCOPES = ('all', 'inner', 'PP')
DET_KEYS = ('DET_TE_vals', 'det_collapse_mode', 'det_open_mode', 'det_theta',
            'det_external_sppr', 'fix_EE_0_cases')
NEGATIVE_TOLERANCE = 1e-10
ENGINE_FILES = ('ModelData.py', 'PPRCalculator.py', 'utils.py')
_PINNED_ENGINES = {}
EE_FLOOR_UPGRADE = 'ee_floor_v1'
# Exact pre-floor scientific bodies, recorded before the authorized change.
# This is a bounded compatibility certificate, not a blanket method exemption.
_EE_FLOOR_PREDECESSORS = {
    'is_model_balanced': 'fbf6295ffd29e9533460f82c5b59f9fbbab1c7a48ec64b027d4857e48f6a21f5',
    'balance_model': 'f6686dd5ec7127321da8c213bbc9eb56e44d43443061939a66f2148de88ca5fe',
    'is_sppr_balanced': '0b408e67ced34318efc7e5aa9cf64d01f40feab578939136b481639ca180f71c',
    'diagnose_sppr': 'c7905b1a32bed0f522fad6ca76d6fa45faa8de07bd1fd78f92158c98b29f7e00',
    '_sample_SPPR_new_forced_balance': 'caabfec6d380cb118c9bcd8d1df942e22fbd84b5a473862f67ed3d6ca6970868',
}
_EE_FLOOR_ADDITIONS = {'validate_ee_floor', 'apply_ee_floor', '_sync_effective_table', '_with_external_mortality'}
_GE_FLOOR_ADDITIONS = {'validate_ge_floor', 'apply_ge_floor', '_configure_floors',
    '_restore_floor_baseline', '_restore_ge_floor_base', '_apply_ge_floor',
    '_apply_ee_floor', '_refresh_floor_balance'}
# Admit the exact prior EE-only calculations without running the new GE default.
_GE_FLOOR_PREDECESSORS = {
    'apply_ee_floor': '69a313ba3a1ebc33ae9a3ea8d0a6bd7294e0547ebbd21dde1f5f201a89df4f99',
    '_sync_effective_table': '773938f04baf1763452c1b7bb8c930939b9ed86ff7ac45abbc97dac5c1dcb087',
    'balance_model': 'a244a11a5d0b9ae28c130296e120a01e33b64fb6ab33bb9c165e61009243a983',
    'diagnose_sppr': '8f819020f9e55b515f63b6cc292e85ae8fa7e39e60b531b5b312737e73a758b0',
}
_EE_ONLY_UPGRADE_AST = 'b8fa34f10863aaf60c41672dabd197d9e541297cdbd7303875ff099011434e99'


# Exact scientific bodies from the GE-first engine before seabird routing.
_SEABIRD_ROUTING_PREDECESSORS = {
    '_configure_floors': '863a28e7838be8fa9858674ff4a45abf5aaf6f74bc412f6e6bddad5985d9912b',
    '_refresh_floor_balance': 'a1fa635e9136212690784686b977030253db333e6e72fcd814d465dce7b940b8',
    '_sync_effective_table': '942a96a532b424396987a1884921e7c4b2a1a3525778ead9a54576742225090d',
    'is_model_balanced': '3c028ef8c9d5cb6b5ba0beb88a103388744522e83afe1d93ae581c9541a7e2df',
    'balance_model': '0a94ad6866d8ad34da07ce8ac62df6a185371fbbf9bcddeed8cec3c1ce1f0bfd',
    '_sppr_unrouted_export': '3b68d24d056dbeb915a76c0c4e3775bdbce8f37b79e9cc54b3a2595a2f3eac52',
    'get_Z': 'a332e9c46daacf4afe23d8f6049b22c93b45930feb20b89428acb0ab5fa8bbad',
    'get_TE': '846061ccb99e288eb9e9f13494bd726848f3cb475f038d089f57ad1f83e7dccb',
    'get_aggregated_TE': '2fb2c6c5cf2dac93e60c3076ff8a3972e60a7a84086f7413975b5e0ff3be22ed',
    'get_TL': 'e8e66c8c03751aa947426c5e536efb4a1fae07d9f8072aca652b991c5ac5e3fa',
    'SPPR_2015': '58ce744d138569bc2f425bf706812a078ffc9df73d15b618d8902c189118e26a',
    '_build_det_BC': '9a75e215925dca080da4c839fd4815ac6af415c6b051210ecedfbbfe38a07495',
    '_solve_det_scaling': 'b9fb5661c59dd6f264b39ade44c8eb30810aeaf918a4f5a87a802a1b3dd843fe',
    'SPPR_new': '25eead80420b418d25ef92f850b7ce97ba2e253ba9241522d276cf27aa7e893f',
    '_SPPR_symbolic_helper_diet_import_as_PP': 'c63f2a15da9853695ea282c32d11643eb2715b7c6e027452b82ecd7065ab68c7',
    '_SPPR_symbolic_helper_diet_import_as_DC': 'f9afc1d2d16bb98c91952f0cda05b52f74bd829492c59d0c65dcd6d4660782dc',
}
_SEABIRD_ROUTING_ADDITIONS = {'_apply_seabird_routing', 'apply_seabird_mortality_routing', '_m0_to_detritus', '_remove_seabird_routing'}
_GE_ONLY_UPGRADE_AST = 'ff083c67498c0d9a9b43e930b165b58d6c4edce4b69cdf9b62a8859837706fba'


def _engine_paths(flags=None, model_path=None):
    paths = {name: ENGINE / name for name in (*ENGINE_FILES, 'create_PPRS_excel.py')}
    flags = flags or {}
    supplied = flags.get('engine_sources')
    if not supplied:
        return paths
    if not isinstance(supplied, dict) or set(supplied) - set(ENGINE_FILES):
        raise ValueError('Unsupported audited engine source names')
    if model_path is None:
        raise ValueError('Audited engine sources require the canonical model path')
    root = Path(model_path).resolve().parent
    hashes = flags.get('engine_source_hashes')
    if not isinstance(hashes, dict) or any(not hashes.get(name) for name in ENGINE_FILES):
        raise ValueError('Audited hashes for PPRCalculator.py, ModelData.py and utils.py are required')
    for name, relative in supplied.items():
        if not isinstance(relative, str) or Path(relative).is_absolute():
            raise ValueError(f'Audited engine source must be model-relative: {name}')
        path = (root / relative).resolve()
        if not path.is_relative_to(root) or not path.is_file():
            raise ValueError(f'Audited engine source missing or outside model: {name}')
        paths[name] = path
    for name in ENGINE_FILES:
        if _hash_bytes(paths[name].read_bytes()) != hashes[name]:
            raise ValueError(f'Audited engine hash mismatch: {name}')
    return paths


def engine_identity(flags=None, model_path=None):
    """Hashes of the actual audited engine and the current canonical registry."""
    identity = {name: _hash_bytes(path.read_bytes())
                for name, path in _engine_paths(flags, model_path).items()}
    calculation = _calculation_engine_path(flags, model_path)
    if calculation is not None:
        identity['calculation/PPRCalculator.py'] = _hash_bytes(calculation.read_bytes())
    derivative = _derivative_engine_path(flags, model_path)
    if derivative is not None:
        label = ('ewe_path_optimization' if flags['audited_replay'].get('ew_e_optimized') is not None
                 else 'symbolic_repair')
        identity[label + '/PPRCalculator.py'] = _hash_bytes(_derivative_source(derivative, flags, model_path))
    return identity


def _derivative_engine_path(flags=None, model_path=None):
    if flags and 'runtime_policy' in flags:
        return _derivative_engine_path(_baseline_flags(flags), model_path)
    replay = _validated_replay(flags, model_path)
    references = {key: replay[key] for key in ('symbolic_repair', 'ew_e_optimized')
                  if replay and replay.get(key) is not None}
    if not references:
        return None
    if len(references) != 1:
        raise ValueError('Audited engine derivatives are mutually exclusive; request one per execution')
    kind, reference = next(iter(references.items()))
    from .audited_runtime import _local_bytes
    root = Path(model_path).resolve().parent
    path, raw = _local_bytes(root, reference, kind)
    base = _calculation_engine_path(flags, model_path) or _engine_paths(flags, model_path)['PPRCalculator.py']
    original = base.read_bytes()
    if _hash_bytes(original) != reference.get('base_sha256'):
        raise ValueError('Audited derivative base hash mismatch')
    if kind == 'symbolic_repair':
        from .symbolic_repairs import repair_symbolic_source
        if reference.get('repair') not in ('symbolic_repairs_v1', 'symbolic_repairs_v2'):
            raise ValueError('Unknown audited symbolic repair')
        derived, _ = repair_symbolic_source(original.decode('utf-8-sig'), repair=reference['repair'])
    else:
        from .ewe_path_optimization import REPAIR, repair_ewe_source
        if reference.get('repair') != REPAIR:
            raise ValueError('Unknown audited EwE optimization')
        derived, _ = repair_ewe_source(original.decode('utf-8-sig'))
    if derived.encode('utf-8') != raw:
        raise ValueError('Audited derivative differs from the checked transformation')
    return path


def _derivative_source(path, flags, model_path):
    if 'runtime_policy' not in flags:
        return path.read_bytes()
    # The old derivative has already been re-derived and authenticated against
    # its old base. Preserve its exact recipe on the requested policy engine.
    base = _calculation_engine_path(flags, model_path).read_bytes().decode('utf-8-sig')
    replay = flags['audited_replay']
    if replay.get('ew_e_optimized') is not None:
        from .ewe_path_optimization import repair_ewe_source
        derived, _ = repair_ewe_source(base)
    else:
        from .symbolic_repairs import repair_symbolic_source, HELPERS_BY_VERSION
        version = replay['symbolic_repair']['repair']
        if version == 'symbolic_repairs_v1' and HELPERS_BY_VERSION['symbolic_repairs_v2'] in base:
            checked, _ = repair_symbolic_source(base, repair='symbolic_repairs_v2')
            base = checked.replace(HELPERS_BY_VERSION['symbolic_repairs_v2'], HELPERS_BY_VERSION[version], 1)
        derived, _ = repair_symbolic_source(base, repair=version)
    return derived.encode('utf-8')


def _with_symbolic_repair(engine, flags, model_path):
    """Load the single explicitly authenticated symbolic or EwE derivative."""
    path = _derivative_engine_path(flags, model_path)
    if path is None:
        return engine
    source = _derivative_source(path, flags, model_path)
    digest = _hash_bytes(source)
    paths = _engine_paths(flags, model_path)
    cache_key = (str(path), digest, tuple(
        (name, str(paths[name]), _hash_bytes(paths[name].read_bytes()))
        for name in ('ModelData.py', 'utils.py')))
    prefix = '_sppr_derivative_' + _hash_bytes(repr(cache_key).encode('utf-8'))
    if prefix not in sys.modules:
        dependency_data = sys.modules[engine[1].__module__]
        dependency_utils = _isolated_module(paths['utils.py'], prefix+'_utils', {})
        _isolated_module(path, prefix, {'ModelData': dependency_data, 'utils': dependency_utils},
                         source_bytes=source)
    module = sys.modules[prefix]
    if module._executed_source_sha256 != digest:
        raise ValueError('Executed derivative hash mismatch')
    return engine[0], engine[1], module.PPRCalculator, module.DEFAULT_DIAGNOSTIC_THRESHOLDS


def _calculation_engine_path(flags=None, model_path=None):
    flags = flags or {}
    upgrade = flags.get('calculation_engine_upgrade')
    if upgrade is None:
        return None
    if upgrade != EE_FLOOR_UPGRADE:
        raise ValueError('Unsupported calculation engine upgrade: '+str(upgrade))
    relative = flags.get('calculation_engine_source')
    calculation = ENGINE/'PPRCalculator.py'
    if relative is not None:
        if model_path is None or not isinstance(relative, str) or Path(relative).is_absolute():
            raise ValueError('Invalid model-relative calculation engine source')
        root = Path(model_path).resolve().parent
        calculation = (root/relative).resolve()
        if not calculation.is_relative_to(root):
            raise ValueError('Calculation engine source outside model')
    expected = flags.get('calculation_engine_sha256')
    if (relative is None and model_path is not None and expected
            and calculation.is_file() and _hash_bytes(calculation.read_bytes()) != expected):
        # A migrated package retains these exact executed bytes. Resolve only
        # its recorded hash, never an arbitrary historical or newer engine.
        retained = Path(model_path).resolve().parent/'results/diagnostics/ee_floor/executed_code'/expected/'PPRCalculator.py'
        if retained.is_file():
            calculation = retained
    if not expected or not calculation.is_file() or _hash_bytes(calculation.read_bytes()) != expected:
        raise ValueError('Recorded calculation engine hash mismatch or source missing')
    return calculation


def _portable_ast_dump(tree):
    """Use the pre-type-parameter AST format for version-independent hashes."""
    for node in ast.walk(tree):
        if getattr(node, 'type_params', None) == []:
            node._fields = tuple(name for name in node._fields if name != 'type_params')
    if sys.version_info >= (3, 13):
        return ast.dump(tree, include_attributes=False, show_empty=True)
    return ast.dump(tree, include_attributes=False)


def _scientific_ast(path, *, portable=False):
    tree = ast.parse(path.read_text(encoding='utf-8-sig'))
    calculator = next(node for node in tree.body
                      if isinstance(node, ast.ClassDef) and node.name == 'PPRCalculator')
    class StripDocstrings(ast.NodeTransformer):
        def visit_FunctionDef(self, node):
            self.generic_visit(node)
            if node.body and isinstance(node.body[0], ast.Expr) and isinstance(node.body[0].value, ast.Constant) and isinstance(node.body[0].value.value, str):
                node.body = node.body[1:]
            return node
    loader_methods = {'__init__', 'from_dict', 'from_modeldata', '_fill_properties',
                      'apply_lim', '_reconcile_normalized_diet_biomass_accum'}
    dump = _portable_ast_dump if portable else ast.dump
    return {node.name: dump(StripDocstrings().visit(node))
            for node in calculator.body if isinstance(node, ast.FunctionDef)
            and node.name not in loader_methods}


def _compatible_scientific_ast(archived_path, calculation_path):
    archived, current = _scientific_ast(archived_path), _scientific_ast(calculation_path)
    if set(archived)-set(current) or set(current)-set(archived)-_EE_FLOOR_ADDITIONS-_GE_FLOOR_ADDITIONS-_SEABIRD_ROUTING_ADDITIONS:
        return False
    differences = {name for name, body in archived.items() if body != current[name]
                   and _hash_bytes(body.encode('utf-8')) != _EE_FLOOR_PREDECESSORS.get(name)}
    if not differences:
        return True
    predecessors = _GE_FLOOR_PREDECESSORS.keys() | _SEABIRD_ROUTING_PREDECESSORS.keys()
    if differences - predecessors:
        return False
    portable = _scientific_ast(archived_path, portable=True)
    return all(_hash_bytes(portable[name].encode('utf-8')) in
               (_GE_FLOOR_PREDECESSORS.get(name), _SEABIRD_ROUTING_PREDECESSORS.get(name))
               for name in differences)


def _isolated_module(path, name, dependencies, *, source_bytes=None):
    """Load unmodified audited source with local engine imports, never aliases.

    Keeping its qualified module in sys.modules supports dataclasses/deepcopy;
    standard ModelData/PPRCalculator/utils names and other models stay untouched.
    Workers receive paths and load their own modules; no calculator is pickled.
    """
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    original_import = builtins.__import__
    def local_import(name, globals=None, locals=None, fromlist=(), level=0):
        if level == 0 and name in dependencies:
            return dependencies[name]
        return original_import(name, globals, locals, fromlist, level)
    module.__dict__['__builtins__'] = {**vars(builtins), '__import__': local_import}
    sys.modules[name] = module
    try:
        executed = path.read_bytes() if source_bytes is None else source_bytes
        exec(compile(executed, str(path), 'exec'), module.__dict__)
        module.__dict__['_executed_source_sha256'] = _hash_bytes(executed)
    except BaseException:
        sys.modules.pop(name, None)
        raise
    return module


def _audited_engine(flags=None, model_path=None):
    replay = _validated_replay(flags, model_path)
    if str(ENGINE) not in sys.path:
        sys.path.insert(0, str(ENGINE))
    import create_PPRS_excel as exporter
    from ModelData import ModelData
    from PPRCalculator import PPRCalculator, DEFAULT_DIAGNOSTIC_THRESHOLDS
    if flags and flags.get('engine_sources'):
        paths = _engine_paths(flags, model_path)
        identity = engine_identity(flags, model_path)
        # Loader differences are precisely why the archived engine is selected.
        # All calculation methods/helpers must remain the canonical algorithms.
        cache_key = tuple((name, str(paths[name]), identity[name]) for name in ENGINE_FILES)
        # Explicit replay executes the authenticated historical algorithms as
        # such; it makes no equivalence claim about today's implementation.
        # Check admission even on a cache hit, so replay cannot weaken an
        # ordinary invocation later in the same process.
        if not replay and not _compatible_scientific_ast(paths['PPRCalculator.py'], ENGINE/'PPRCalculator.py'):
            raise ValueError('Audited engine scientific methods differ from the canonical supported algorithms')
        if cache_key not in _PINNED_ENGINES:
            prefix = '_sppr_audited_' + _hash_bytes(repr(cache_key).encode('utf-8'))
            data = _isolated_module(paths['ModelData.py'], prefix + '_ModelData', {})
            utility = _isolated_module(paths['utils.py'], prefix + '_utils', {})
            calculator = _isolated_module(paths['PPRCalculator.py'], prefix + '_PPRCalculator',
                                          {'ModelData': data, 'utils': utility})
            _PINNED_ENGINES[cache_key] = (exporter, data.ModelData, calculator.PPRCalculator,
                                         calculator.DEFAULT_DIAGNOSTIC_THRESHOLDS)
        return _PINNED_ENGINES[cache_key]
    return exporter, ModelData, PPRCalculator, DEFAULT_DIAGNOSTIC_THRESHOLDS


def _engine(flags=None, model_path=None):
    """Use immutable audited loading, and an explicitly identified calculation upgrade."""
    replay = _validated_replay(flags, model_path)
    calculation_path = _calculation_engine_path(flags, model_path)
    audited = _audited_engine(flags, model_path)
    if calculation_path is None:
        return _with_symbolic_repair(audited, flags, model_path)
    paths = _engine_paths(flags, model_path)
    if not replay and not _compatible_scientific_ast(paths['PPRCalculator.py'], calculation_path):
        raise ValueError('Audited engine scientific methods differ from the supported EE-floor upgrade')
    # Explicit upgrades execute the bound source bytes, even when a standard
    # module was imported before a code update in this Python process.
    def scientific_module(path):
        tree = ast.parse(path.read_text(encoding='utf-8-sig'))
        class Strip(ast.NodeTransformer):
            def visit_FunctionDef(self, node):
                self.generic_visit(node)
                if node.body and isinstance(node.body[0], ast.Expr) and isinstance(node.body[0].value, ast.Constant) and isinstance(node.body[0].value.value, str):
                    node.body = node.body[1:]
                return node
        return _portable_ast_dump(Strip().visit(tree))
    if not replay:
        recorded_ast = scientific_module(calculation_path)
        if (recorded_ast != scientific_module(ENGINE/'PPRCalculator.py')
                and _hash_bytes(recorded_ast.encode('utf-8')) not in {_EE_ONLY_UPGRADE_AST, _GE_ONLY_UPGRADE_AST}):
            raise ValueError('Calculation engine is not the supported EE-floor implementation')
    module_key = (str(calculation_path), flags['calculation_engine_sha256'],
                  tuple((name, str(paths[name]), _hash_bytes(paths[name].read_bytes())) for name in ENGINE_FILES))
    prefix = '_sppr_calculation_'+_hash_bytes(repr(module_key).encode('utf-8'))
    if prefix not in sys.modules:
        dependency_data = sys.modules[audited[1].__module__]
        dependency_utils = _isolated_module(paths['utils.py'], prefix+'_utils', {})
        _isolated_module(calculation_path, prefix, {'ModelData': dependency_data, 'utils': dependency_utils})
    module = sys.modules[prefix]
    if module._executed_source_sha256 != flags['calculation_engine_sha256']:
        raise ValueError('Executed calculation engine bytes differ from their recorded hash')
    return _with_symbolic_repair((audited[0], audited[1], module.PPRCalculator,
                                 module.DEFAULT_DIAGNOSTIC_THRESHOLDS), flags, model_path)


def method_inventory():
    """Return the live canonical exporter inventory, in its defined order."""
    return tuple(_engine()[0].ALL_METHOD_KEYS)


def _defaults(callable_):
    return {name: p.default for name, p in inspect.signature(callable_).parameters.items()
            if name != 'self' and p.default is not inspect.Parameter.empty}


def _validated_replay(flags, model_path):
    if not isinstance(flags, dict) or 'audited_replay' not in flags:
        return None
    from .audited_runtime import validate_replay
    return validate_replay(flags, model_path)


def _require_supported_runtime_initialization(flags):
    """Refuse custom retained scenarios before touching a stock engine/loader."""
    if flags is None or 'runtime_initialization' not in flags:
        return
    initialization = flags['runtime_initialization']
    if isinstance(initialization, dict) and not initialization:
        return
    detail = ('Unsupported retained runtime initialization' if isinstance(initialization, dict)
              else 'Malformed runtime_initialization declaration')
    raise ValueError('Configuration unavailable: '+detail+'; use authenticated saved runtime evidence. '
                     'Stock reconstruction of this scenario is not supported.')


def _constructor(flags, model_path=None):
    replay = _validated_replay(flags, model_path)
    if replay and replay['mode'] == 'completed_runtime':
        supplied = flags.get('constructor')
        if not isinstance(supplied, dict) or not supplied:
            raise ValueError('Audited runtime replay requires recorded constructor settings')
        return copy.deepcopy(supplied)
    _require_supported_runtime_initialization(flags)
    _, _, calculator, _ = _audited_engine(flags, model_path)
    supplied = flags.get('constructor')
    if not isinstance(supplied, dict):
        raise ValueError('Audited constructor settings are required; stock loading is not permitted')
    defaults = _defaults(calculator.from_modeldata)
    if _calculation_engine_path(flags, model_path) is not None:
        calculation = _engine(flags, model_path)[2]
        calculation.validate_ee_floor(supplied.get('use_ee_floor'), supplied.get('ee_floor'))
        defaults.update(use_ee_floor=True, ee_floor=.1)
        for name in ('use_ge_floor', 'ge_floor'):
            defaults.pop(name, None)
        defaults.update({name: value for name, value in _defaults(calculation.from_modeldata).items()
                         if name in ('use_ge_floor', 'ge_floor')})
    if 'use_ge_floor' in defaults:
        # Omission in audited settings predates GE flooring. A fresh calculator
        # or standalone export uses the constructor default instead.
        defaults['use_ge_floor'] = False
    unknown = set(supplied) - set(defaults)
    if unknown:
        raise ValueError(f'Unknown audited constructor settings: {sorted(unknown)}')
    return {**defaults, **supplied}


def method_settings(key, flags, model_path=None, *, resolved_engine=None):
    """Resolve canonical variant settings while preserving audited detritus choices."""
    exporter, _, calculator, thresholds = resolved_engine or _engine(flags, model_path)
    if key not in exporter.SPEC_BY_KEY:
        raise KeyError(f'Unknown canonical SPPR method: {key}')
    source_resolved = exporter.SPEC_BY_KEY[key].source_resolved
    option = ('With Egestion' if 'WithEgestion' in key else
              'GE' if '_GE' in key else 'TE' if '_TE' in key else None)
    recorded = flags.get('methods', {}).get(option, {})
    diagnostic_settings = flags.get('diagnostics', {})
    det = {k: v for k, v in _defaults(calculator.SPPR_new).items() if k in DET_KEYS}
    det.update({k: v for k, v in diagnostic_settings.items() if k in DET_KEYS})
    det.update({k: v for k, v in recorded.items() if k in DET_KEYS})
    kwargs = {}
    if key == 'SPPR_1986':
        target = 'SPPR_1986'
    elif key.startswith('SPPR_1995'):
        target = 'SPPR_1995'
        kwargs = {'global_TE': .1 if key.endswith('TE0.1') else 'mean',
                  'weights': 'catch' if key.endswith('_catch') else 'consumption'}
    elif key.startswith('Ulanowicz_'):
        target = 'SPPR_EwE_Ulanowicz'
        kwargs = {'TE_option': 'global' if 'global' in key else 'TE',
                  'global_TE': 'mean' if 'global' in key else None, 'use_EE': False,
                  'weights': 'catch' if key.endswith('_catch') else 'consumption'}
    elif key.startswith('EwE_'):
        target = 'SPPR_EwE'
        use_ee = key == 'EwE_TE_EE'
        kwargs = {'TE_option': 'TE', 'use_EE': use_ee, 'return_paths': use_ee,
                  'silent': True, 'max_paths': 100_000}
    elif key == 'SPPR_2015':
        target = 'SPPR_2015'
    elif key.startswith('new_'):
        target = 'diagnose_sppr'
        kwargs = {**det, 'TE_option': option, 'short': False, 'flat': False,
                  'return_sppr': True,
                  'thresholds': {**thresholds, **diagnostic_settings.get('thresholds', {})}}
        if key == 'new_TE_noEEfix':
            kwargs['fix_EE_0_cases'] = False
        elif key == 'new_TE_EEfix':
            kwargs['fix_EE_0_cases'] = True
    elif key.startswith('sym_'):
        target = 'SPPR_symbolic'
        kwargs = {**_defaults(calculator.SPPR_symbolic), **det, 'TE_option': option,
                  'diet_import_option': 'as_PP' if key.endswith('_asPP') else 'as_DC'}
    elif key.startswith('MC_'):
        target = 'monte_carlo_SPPR'
        mc = flags.get('mc', {})
        kwargs = {**_defaults(calculator.monte_carlo_SPPR),
                  **{k: v for k, v in det.items() if k != 'fix_EE_0_cases'},
                  'n_samples': mc.get('n_samples', exporter.DEFAULT_MC_SAMPLES),
                  'TE_error_percent': mc.get('TE_error_percent', 10),
                  'TE_error_cut_percent': mc.get('TE_error_cut_percent', 20),
                  'TE_option': option, 'kind': 'new', 'silent': True,
                  'exclude_diverged': True, 'return_diagnostics': True,
                  'method_kwargs': {'fix_EE_0_cases': True if option == 'TE' else det['fix_EE_0_cases']}}
    else:
        raise ValueError(f'Canonical method has no full-return adapter: {key}')
    return {'method': key, 'target': target, 'kwargs': kwargs,
            'source_resolved': source_resolved,
            'description': exporter.SPEC_BY_KEY[key].description,
            'seed': flags.get('mc', {}).get('seed') if key.startswith('MC_') else None,
            'mc_policy_origin': ({name: ('audited settings' if name in flags.get('mc', {}) else
                'canonical exporter execution policy; no historical value inferred')
                for name in ('n_samples','TE_error_percent','TE_error_cut_percent','seed')}
                if key.startswith('MC_') else None)}


def method_settings_inventory(keys, flags, model_path):
    """Authenticate one immutable engine for the method settings of a single execution."""
    engine = _engine(flags, model_path)
    return {key: method_settings(key, flags, model_path, resolved_engine=engine) for key in keys}


def _mask_kind(value):
    if value is None or value is pd.NA or value is pd.NaT:
        return 'null'
    if isinstance(value, (float, np.floating)):
        if math.isnan(value):
            return 'nan'
        if math.isinf(value):
            return 'positive_infinity' if value > 0 else 'negative_infinity'
    return None


def encode_lossless(value):
    """JSON-safe typed representation, with distinct null and nonfinite masks."""
    if isinstance(value, pd.DataFrame):
        raw = value.to_numpy(dtype=object)
        return {'type': 'dataframe', 'index': encode_lossless(value.index.tolist()),
                'index_names': encode_lossless(list(value.index.names)),
                'columns': encode_lossless(value.columns.tolist()),
                'column_names': encode_lossless(list(value.columns.names)),
                'dtypes': [str(dtype) for dtype in value.dtypes],
                'shape': list(raw.shape), 'data': encode_lossless(raw.tolist()),
                'masks': {kind: [[_mask_kind(cell) == kind for cell in row] for row in raw]
                          for kind in ('null', 'nan', 'positive_infinity', 'negative_infinity')}}
    if isinstance(value, pd.Series):
        return {'type': 'series', 'name': encode_lossless(value.name),
                'frame': encode_lossless(value.to_frame())}
    if isinstance(value, np.ndarray):
        flat = value.ravel().tolist()
        return {'type': 'ndarray', 'dtype': str(value.dtype), 'shape': list(value.shape),
                'data': encode_lossless(value.tolist()),
                'masks': {kind: np.array([_mask_kind(cell) == kind for cell in flat],
                                        dtype=bool).reshape(value.shape).tolist()
                          for kind in ('null', 'nan', 'positive_infinity', 'negative_infinity')}}
    kind = _mask_kind(value)
    if kind:
        return None if kind == 'null' else {'type': 'float', 'value': kind}
    if isinstance(value, np.generic):
        return encode_lossless(value.item())
    if isinstance(value, dict):
        if all(isinstance(k, str) for k in value):
            return {k: encode_lossless(v) for k, v in value.items()}
        return {'type': 'mapping', 'items': [[encode_lossless(k), encode_lossless(v)]
                                            for k, v in value.items()]}
    if isinstance(value, tuple):
        return {'type': 'tuple', 'items': [encode_lossless(v) for v in value]}
    if isinstance(value, (list, set)):
        return [encode_lossless(v) for v in value]
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    if isinstance(value, Path):
        return str(value)
    import sympy
    if isinstance(value, sympy.Basic):
        return {'type': 'sympy', 'srepr': sympy.srepr(value), 'text': str(value)}
    if isinstance(value, sympy.MatrixBase):
        return {'type': 'sympy_matrix', 'shape': list(value.shape),
                'data': encode_lossless(value.tolist())}
    raise TypeError(f'Unrecognized evidence type: {type(value).__module__}.{type(value).__name__}')


def _json_bytes(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'),
                      allow_nan=False).encode('utf-8')


def diagnostics_for_table(value):
    """Restore diagnostic keys; blank nonfinite cells without altering evidence."""
    if isinstance(value, list):
        return [diagnostics_for_table(item) for item in value]
    if isinstance(value, dict):
        if set(value) == {'type', 'value'} and value['type'] == 'float' and value['value'] in {
                'nan', 'positive_infinity', 'negative_infinity'}:
            return None
        if set(value) == {'type', 'items'} and value['type'] == 'mapping':
            return {diagnostics_for_table(key): diagnostics_for_table(item)
                    for key, item in value['items']}
        if set(value) == {'type', 'items'} and value['type'] == 'tuple':
            return tuple(diagnostics_for_table(item) for item in value['items'])
        return {key: diagnostics_for_table(item) for key, item in value.items()}
    return value


def _hash_bytes(data):
    return hashlib.sha256(data).hexdigest()


def _runtime(model):
    fields = ('_groups_df', '_DC', '_det_fate', 'p', 'q', 'catch', 'predation',
              'growth', 'immigration', 'emigration', 'net_migration', 'respiration',
              'egestion', 'M0', 'det_export', 'EE', 'GE', 'GS', 'TL', 'seq2name',
              'name2seq', 'diet_normalization_rows', 'diet_normalization_balance_ledger',
              'balance_BA_after_DC_normalization', 'use_ee_floor', 'ee_floor',
              'EE_before_floor', 'M0_before_floor', 'source_EE', 'source_M0',
              'external_mortality_export', 'ee_floor_ledger', 'ee_floor_info', '_ee_floor_base',
              'ee_threshold', 'use_ge_floor', 'ge_floor', 'ge_floor_export', 'ge_floor_info', '_ge_floor_base',
              '_source_groups_before_completion', '_initialization_settings',
              '_discard_returns', 'discard_returns_metadata', 'seabird_groups',
              'seabird_mortality_export', '_seabird_routing_base')
    return encode_lossless({k: getattr(model, k) for k in fields if hasattr(model, k)})


def _baseline_flags(flags):
    baseline = dict(flags)
    policy = baseline.pop('runtime_policy')
    for key in ('calculation_engine_upgrade', 'calculation_engine_sha256', 'calculation_engine_source'):
        baseline.pop(key, None)
    baseline.update(policy['baseline_engine'])
    return baseline


def _load_run_policy(model_path, flags):
    """Replay the audited baseline before overriding the requested runtime assumptions."""
    baseline = _baseline_flags(flags)
    policy = flags['runtime_policy']
    model, source, notices = _load(model_path, _constructor(baseline, model_path), baseline)
    model.__class__ = _engine(flags, model_path)[2]
    ee = (policy['use_ee_floor'], policy['ee_floor'], policy['ee_threshold'])
    ge = (policy['use_ge_floor'], policy['ge_floor'])
    model._configure_floors(ee, ge)
    if (model.use_ge_floor, model.ge_floor) != ge or (
            model.use_ee_floor, model.ee_floor, model.ee_threshold) != ee:
        raise ValueError('Restored calculator did not realize the requested GE-first floor settings')
    groups = policy['seabirds']
    if any(model.seq2name.get(seq) != name for seq, name in groups):
        raise ValueError('Documented seabird IDs do not match the completed runtime')
    model.apply_seabird_mortality_routing([seq for seq, _ in groups])
    if groups:
        ids = [seq for seq, _ in groups]
        np.testing.assert_equal(model._m0_to_detritus().loc[ids].to_numpy(), np.zeros(len(ids)))
    notices.append('Explicit calculation policy applied to audited runtime: GE first, EE second, then seabird mortality routing.')
    return model, source, notices


def _load(model_path, constructor, flags=None):
    if flags and 'runtime_policy' in flags:
        return _load_run_policy(model_path, flags)
    replay = _validated_replay(flags, model_path)
    if replay and replay['mode'] == 'completed_runtime':
        from .audited_runtime import restore_runtime
        return restore_runtime(_engine(flags, model_path)[2], flags, model_path)
    _require_supported_runtime_initialization(flags)
    _, modeldata, calculator, _ = _engine(flags, model_path)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always')
        source = modeldata(str(model_path))
        if _calculation_engine_path(flags, model_path) is None:
            model = calculator.from_modeldata(source, **constructor)
        else:
            _, _, loader, _ = _audited_engine(flags, model_path)
            ge_options = {k: constructor[k] for k in ('use_ge_floor', 'ge_floor') if k in constructor}
            options = {k:v for k,v in constructor.items()
                       if k not in ('use_ee_floor', 'ee_floor', 'use_ge_floor', 'ge_floor')}
            loader_parameters = inspect.signature(loader.from_modeldata).parameters
            if 'use_ee_floor' in loader_parameters:
                options.update(use_ee_floor=False, ee_floor=constructor['ee_floor'])
            if 'use_ge_floor' in loader_parameters:
                options['use_ge_floor'] = False
            model = loader.from_modeldata(source, **options)
            model.__class__ = calculator
            model._initialization_settings = copy.deepcopy(constructor)
            if ge_options:
                model._configure_floors(
                    (constructor['use_ee_floor'], constructor['ee_floor'], constructor.get('ee_threshold', .1)),
                    (ge_options['use_ge_floor'], ge_options['ge_floor']))
            else:
                model.apply_ee_floor(constructor['use_ee_floor'], constructor['ee_floor'])
    source_state = encode_lossless({'groups': source.groups_data, 'diet': source.DC,
                                    'detritus_fate': source.det_fate})
    return model, source_state, [f'{w.category.__name__}: {w.message}' for w in caught]


def _error():
    kind, exc, _ = sys.exc_info()
    return {'type': kind.__name__, 'message': str(exc), 'traceback': traceback.format_exc()}


def _group_metadata(model):
    types = _engine()[0]._group_type_map(model)
    return [{'id': int(seq), 'name': str(model.seq2name[seq]), 'type': types.get(int(seq)),
             'synthetic': types.get(int(seq)) == 'Import'} for seq in model.get_groups_df().index]


def _numeric(value):
    return float(value) if isinstance(value, (int, float, np.number)) and np.isfinite(value) else None


def _extract_result(model, settings, result):
    exporter = _engine()[0]
    target = settings['target']
    diagnostic = result[0] if target == 'diagnose_sppr' else None
    raw = (result[1] if target in ('diagnose_sppr', 'SPPR_symbolic') else
           result[0] if isinstance(result, tuple) else result)
    if raw is None:
        return {'scopes': {scope: {} for scope in SCOPES},
                'annual_status': {scope: 'unavailable: returned no coefficients' for scope in SCOPES},
                'diagnostics': encode_lossless(diagnostic), 'source_matrix': None,
                'negative_entries': [], 'reconciliation': {'scope_sums_verified': True}}
    frame = exporter._to_seq_frame(model, raw)
    if not frame.index.is_unique or not frame.columns.is_unique:
        raise ValueError('Returned SPPR matrix has duplicate axes')
    values = frame.to_numpy(dtype=float)
    scope_sums = exporter._source_sums(model, frame, settings['source_resolved'])
    scopes = {scope: {str(model.seq2name[index]): _numeric(value)
                     for index, value in scope_sums[sum_key].items()}
              for scope, sum_key in [('all','SUM_ALL'),('inner','SUM_INNER'),('PP','SUM_PP')]}
    negatives = [{'method': settings['method'], 'matrix': 'SPPR', 'recipient_id': int(frame.index[i]),
                  'recipient_name': str(model.seq2name[frame.index[i]]),
                  'source_id': encode_lossless(frame.columns[j]),
                  'source_name': str(model.seq2name.get(frame.columns[j], frame.columns[j])),
                  'value': float(values[i,j]), 'tolerance': NEGATIVE_TOLERANCE}
                 for i,j in np.argwhere(values < -NEGATIVE_TOLERANCE)]
    mc = None
    if target == 'monte_carlo_SPPR':
        mc = {**result[5], 'n_samples': settings['kwargs']['n_samples'], 'reject_frac': result[2]}
    annual = {}
    for scope in SCOPES:
        if scope == 'PP' and not settings['source_resolved']:
            status = 'unavailable: source scope unsupported'
        elif not any(v is not None for v in scopes[scope].values()):
            status = 'unavailable: no finite coefficients'
        elif np.isinf(values).any():
            status = 'unavailable: nonfinite source contributions'
        elif negatives:
            status = 'FAIL: negative SPPR in a source-model group'
        elif diagnostic and diagnostic.get('status') == 'FAIL':
            status = 'FAIL: configuration diagnostic'
        elif mc and mc['n_accepted'] / mc['n_samples'] < .8:
            status = f"unavailable: MC acceptance {mc['n_accepted']}/{mc['n_samples']} below 80%"
        else:
            status = 'ok'
        annual[scope] = status
    # JSON preserves finite IEEE doubles. Reopen and independently sum the saved
    # matrix by explicit source membership before claiming coefficient equivalence.
    encoded = encode_lossless(frame)
    reopened = json.loads(_json_bytes(encoded))
    restored = np.array([[float(cell) if not isinstance(cell, dict) and cell is not None else
                         (np.nan if cell is None or cell['value'] == 'nan' else
                          np.inf if cell['value'] == 'positive_infinity' else -np.inf)
                         for cell in row] for row in reopened['data']])
    np.testing.assert_equal(restored, values)
    for scope, sum_key in [('all','SUM_ALL'),('inner','SUM_INNER'),('PP','SUM_PP')]:
        if scope == 'PP' and not settings['source_resolved']:
            continue
        omitted = set(model.get_Import_seq()) if scope != 'all' else set()
        if scope == 'PP':
            omitted.update(model.get_DET_seq())
        selected = [j for j,col in enumerate(frame.columns) if col not in omitted]
        for i,index in enumerate(frame.index):
            cells = restored[i, selected]
            expected = float(np.nansum(cells)) if np.any(~np.isnan(cells)) else np.nan
            np.testing.assert_allclose(expected, scope_sums[sum_key].loc[index], rtol=1e-12, atol=1e-12, equal_nan=True)
    return {'scopes': scopes, 'annual_status': annual, 'diagnostics': encode_lossless(diagnostic),
            'mc_diagnostics': encode_lossless(mc), 'source_matrix': encoded,
            'negative_entries': negatives, 'reconciliation': {'scope_sums_verified': True,
                'source_matrix_masks_verified': True, 'unique_axes': True,
                'rtol': 1e-12, 'atol': 1e-12}}


def _run(model, settings):
    model = copy.deepcopy(model)
    before = _runtime(model)
    started = time.monotonic()
    state = np.random.get_state()
    retained_return = None
    caught = []
    try:
        if settings['seed'] is not None:
            np.random.seed(settings['seed'])
        rng_before = encode_lossless(np.random.get_state()) if settings['method'].startswith('MC_') else None
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter('always')
            result = getattr(model, settings['target'])(**settings['kwargs'])
        retained_return = encode_lossless(result)
        extracted = _extract_result(model, settings, result)
        after = _runtime(model)
        restrictions = sorted(set(status for status in extracted['annual_status'].values()
                                  if status != 'ok'))
        return {'status': 'ok', 'reason': '; '.join(restrictions), **extracted, 'return': retained_return,
                'runtime_before': before, 'runtime_after': after,
                'runtime_before_sha256': _hash_bytes(_json_bytes(before)),
                'runtime_after_sha256': _hash_bytes(_json_bytes(after)),
                'rng_before': rng_before,
                'warnings': [f'{w.category.__name__}: {w.message}' for w in caught],
                'elapsed_seconds': time.monotonic() - started}
    except Exception:
        return {'status': 'failed', 'reason': 'Method execution or evidence reconciliation failed',
                'exception': _error(), 'runtime_before': before, 'runtime_after': _runtime(model),
                'return': retained_return, 'warnings': [f'{w.category.__name__}: {w.message}' for w in caught],
                'elapsed_seconds': time.monotonic() - started}
    finally:
        if settings['seed'] is not None:
            np.random.set_state(state)


def _worker(connection, model_path, constructor, flags, adapter_sha256=None):
    try:
        # None retains call compatibility for already-running older parents;
        # every invocation from this revision supplies its imported identity.
        if adapter_sha256 is not None and adapter_sha256 != ADAPTER_SOURCE_SHA256:
            raise ValueError('Worker adapter revision differs from the parent execution')
        model, source, notices = _load(model_path, constructor, flags)
        connection.send({'status': 'ready', 'source_state': source, 'runtime': _runtime(model),
                         'groups': _group_metadata(model), 'warnings': notices})
    except Exception:
        connection.send({'status': 'constructor_failed', 'exception': _error()})
        connection.close()
        return
    try:
        while True:
            settings = connection.recv()
            if settings is None:
                return
            connection.send(_run(model, settings))
    except (EOFError, BrokenPipeError):
        pass
    finally:
        connection.close()


def _save(path, document):
    raw = _json_bytes(document)
    compressed = gzip.compress(raw, mtime=0)
    path.write_bytes(compressed)
    if gzip.decompress(path.read_bytes()) != raw:
        raise IOError(f'Evidence round trip failed: {path}')
    return {'path': path.name, 'sha256': _hash_bytes(compressed), 'availability': 'present'}


def _save_constructor(directory, identity, initial):
    """A restart or later invocation cannot replace an earlier initialization."""
    document = {'schema_version': 1, 'identity': identity, 'constructor_outcome': initial}
    compressed = gzip.compress(_json_bytes(document), mtime=0)
    digest = _hash_bytes(compressed)
    path = directory / ('constructor-' + digest + '.json.gz')
    if path.exists():
        if path.read_bytes() != compressed:
            raise ValueError('Immutable constructor evidence changed: ' + str(path))
    else:
        with path.open('xb') as stream:
            stream.write(compressed)
    return {'path': path.name, 'sha256': digest, 'availability': 'present'}


def compute_methods(model_path, flags, method_keys, evidence_dir, progress=print, *, method_timeout=None):
    """Return coefficients/outcomes and save full returns beneath ``evidence_dir``.

    ``flags`` contains the audited ``constructor`` and either per-option
    ``methods`` configuration or common ``diagnostics`` settings. Optional ``mc``
    settings document samples/error/clip/seed; absent MC settings use the existing
    canonical exporter settings (100 draws, 10%/20%, unseeded). Failures never
    become numeric zeros or scientific diagnostic grades. This function does not
    authorize publication or researcher approval.
    """
    model_path, evidence_dir = Path(model_path).resolve(), Path(evidence_dir).resolve()
    keys = list(method_keys)
    if len(keys) != len(set(keys)):
        raise ValueError('Method keys must be unique')
    supplied_flags = flags
    flags = flags if isinstance(flags, dict) else {}
    registry = _engine()[0]
    for key in keys:
        if key not in registry.SPEC_BY_KEY:
            raise KeyError(f'Unknown canonical SPPR method: {key}')
    configuration_error = None
    try:
        constructor = _constructor(flags, model_path)
        settings = method_settings_inventory(keys, flags, model_path)
        executed_hashes = engine_identity(flags, model_path)
    except (TypeError, ValueError, OSError, ImportError, SyntaxError):
        constructor, configuration_error = None, _error()
        executed_hashes = None
        settings = {key: {'method': key, 'source_resolved': registry.SPEC_BY_KEY[key].source_resolved,
                         'target': None, 'kwargs': None, 'configuration_unavailable': True} for key in keys}
    default_timeout = (flags.get('method_timeout_seconds', 180.)
                       if method_timeout is None else method_timeout)
    evidence_dir.mkdir(parents=True, exist_ok=True)
    model_bytes = model_path.read_bytes()
    identity = {'model_id': model_path.parent.name, 'model_sha256': _hash_bytes(model_bytes),
                'flags': encode_lossless(supplied_flags), 'constructor': constructor,
                'engine_hashes': executed_hashes,
                'adapter_sha256': ADAPTER_SOURCE_SHA256,
                'environment': {'python': sys.version, 'platform': platform.platform(),
                                'numpy': np.__version__, 'pandas': pd.__version__}}
    answer = {**identity, 'methods': {}, 'groups': [], 'diagnostic_rows': []}
    process = connection = model = None
    local_initial = local_reference = worker_initial = worker_reference = None
    if configuration_error:
        initial = {'status':'configuration_unavailable', 'exception':configuration_error}
        configuration_reference = _save_constructor(evidence_dir, identity, initial)

    def close_worker():
        nonlocal process, connection, worker_initial, worker_reference
        if process is not None:
            if process.is_alive():
                process.terminate()
            process.join(timeout=5)
        if connection is not None:
            connection.close()
        process = connection = None
        worker_initial = worker_reference = None

    try:
        for key in keys:
            timeout = flags.get('method_timeout_overrides_seconds', {}).get(key, default_timeout)
            if timeout is not None and timeout < 0:
                raise ValueError('Method timeout cannot be negative')
            if progress:
                progress(f'{model_path.parent.name}: {key}')
            if configuration_error:
                constructor_reference = configuration_reference
            elif timeout:
                if process is None:
                    parent, child = mp.get_context('spawn').Pipe()
                    process = mp.get_context('spawn').Process(target=_worker,
                        args=(child,str(model_path),constructor,flags,ADAPTER_SOURCE_SHA256), daemon=True)
                    try:
                        process.start()
                        child.close()
                        connection = parent
                        worker_initial = (connection.recv() if connection.poll(300) else
                                   {'status':'constructor_timeout', 'reason':'Constructor exceeded 300 seconds'})
                    except Exception:
                        worker_initial = {'status':'constructor_failed', 'exception':_error()}
                    worker_reference = _save_constructor(evidence_dir, identity, worker_initial)
                initial, constructor_reference = worker_initial, worker_reference
            else:
                if model is None:
                    try:
                        model, source, notices = _load(model_path, constructor, flags)
                        local_initial = {'status':'ready','source_state':source,'runtime':_runtime(model),
                                   'groups':_group_metadata(model),'warnings':notices}
                    except Exception:
                        model = None
                        local_initial = {'status':'constructor_failed','exception':_error()}
                    local_reference = _save_constructor(evidence_dir, identity, local_initial)
                initial, constructor_reference = local_initial, local_reference
            answer['groups'] = initial.get('groups', [])
            answer['constructor_evidence'] = copy.deepcopy(constructor_reference)
            if initial['status'] != 'ready':
                outcome = {'status':'NOT_RUN','reason':f"Constructor unavailable: {initial['status']}",
                           'constructor_outcome':initial}
                if initial.get('exception'):
                    outcome['reason'] += ': ' + initial['exception']['message']
            elif timeout:
                try:
                    connection.send(settings[key])
                    if connection.poll(timeout):
                        outcome = connection.recv()
                    else:
                        outcome = {'status':'timeout', 'reason':f'Method exceeded {timeout:g} seconds',
                                   'timeout_seconds':timeout}
                        close_worker()
                except Exception:
                    outcome = {'status':'crashed', 'reason':'Method worker ended without a result',
                               'exception':_error()}
                    close_worker()
            else:
                outcome = _run(model, settings[key])
            outcome.setdefault('scopes', {scope:{} for scope in SCOPES})
            outcome.setdefault('annual_status', {scope:f"unavailable: {outcome['status']}" for scope in SCOPES})
            if outcome.get('exception'):
                outcome['reason'] += ': ' + outcome['exception']['type'] + ': ' + outcome['exception']['message']
            document = {'schema_version':1, 'identity':identity, 'settings':encode_lossless(settings[key]),
                        'constructor_evidence':copy.deepcopy(constructor_reference),
                        'method_timeout_seconds': timeout,
                        'timestamp':datetime.now(timezone.utc).isoformat(),
                        'groups':answer['groups'], 'matrix_orientation':'recipient groups by basal sources',
                        'sppr_units':'wet-weight primary production equivalent per wet-weight unit of group catch',
                        'scope_definitions':{'all':'all returned basal sources','inner':'all except Import',
                                             'PP':'all except Import and detritus; unavailable for scalar methods'},
                        'decomposition_available':settings[key]['source_resolved'], **outcome}
            evidence = _save(evidence_dir/f'{key}.json.gz', document)
            answer['methods'][key] = {k:v for k,v in outcome.items()
                if k not in ('return','source_matrix','runtime_before','runtime_after','rng_before','constructor_outcome')}
            answer['methods'][key]['settings'] = settings[key]
            answer['methods'][key]['evidence'] = evidence
            answer['methods'][key]['constructor_evidence'] = copy.deepcopy(constructor_reference)
            if outcome.get('diagnostics'):
                answer['diagnostic_rows'].append({'method':key, **outcome['diagnostics']})
            if model_path.read_bytes() != model_bytes:
                raise RuntimeError('Canonical model changed during execution; refuse mixed-version publication')
    finally:
        close_worker()
    answer['evidence_index'] = _save(evidence_dir/'method_coverage.json.gz',
                                    {'schema_version':1, **answer})
    return answer
