"""Construction and conservation tests for the shared GE/EE export sink."""
import copy

import pandas as pd
import pytest

from test_ee_floor import PPRCalculator, calc, imported_state, state
from ModelData import ModelData


def low_ge_state(production=2., *, ee=0., with_import=False):
    data = imported_state() if with_import else state()
    groups = data['_groups_df']
    groups.loc[3, ['p', 'M0', 'biomass_accum', 'respiration']] = [
        production, production * (1 - ee), production * ee, 80 - production]
    groups.loc[3, 'group_name'] = 'Marine mammal'
    data['seq2name'] = groups.group_name.to_dict()
    data['name2seq'] = {name: seq for seq, name in data['seq2name'].items()}
    return data


@pytest.mark.parametrize('use_ee_floor', [True, False])
def test_default_ge_floor_moves_consumer_above_ee_cutoff(use_ee_floor):
    data = low_ge_state(production=1., ee=.02)
    original = data['_groups_df'].copy()
    base = calc(data=data, use_ee_floor=False, use_ge_floor=False)
    model = calc(data=data, use_ee_floor=use_ee_floor)
    pd.testing.assert_frame_equal(data['_groups_df'], original)
    assert model.use_ge_floor is True
    assert model.ge_floor == .03
    assert model.p[3] == 3.
    assert model.GE[3] == .03
    assert model.EE[3] == pytest.approx(.673333333333)
    assert model.EE_before_floor[3] == model.EE[3]
    assert model.respiration[3] == 77.
    assert model.ge_floor_export[3] == 2.
    assert model.ee_floor_ledger.loc[3, 'external_mortality_export'] == 0.
    assert model.external_mortality_export[3] == 2.
    groups = model.get_groups_df()
    assert groups.loc[3, 'pb'] == .3
    assert groups.loc[3, 'external_mortality_export'] == model.external_mortality_export[3]
    pd.testing.assert_frame_equal(groups.loc[[2, 1], base._groups_df.columns],
                                  base._groups_df.loc[[2, 1]])
    for field in ('q', 'M0', 'growth', 'catch', 'predation', 'immigration', 'emigration',
                  'net_migration', 'egestion', 'det_export', '_DC', '_det_fate'):
        actual, expected = getattr(model, field), getattr(base, field)
        if isinstance(actual, pd.Series):
            pd.testing.assert_series_equal(actual, expected)
        else:
            pd.testing.assert_frame_equal(actual, expected)
    assert model.is_model_balanced()[0]
    for option in ('GE', 'TE', 'With Egestion'):
        sppr, _, _ = model.SPPR_new(TE_option=option)
        assert model.is_sppr_balanced(sppr, TE_option=option)[0]
    report = model.diagnose_sppr()
    assert report['model_input']['external_mortality_export'] == 2.
    assert report['config']['ge_floor_assumption']['ge_floor_export_total'] == 2.
    model.external_mortality_export.loc[3] -= model.ge_floor_export[3]
    assert not model.is_model_balanced()[0]
    assert not model.is_sppr_balanced(model.SPPR_new(TE_option='GE')[0])[0]


def test_symbolic_diet_import_balance_counts_shared_sink_once():
    data = low_ge_state(with_import=True)
    baseline = calc(data=data, use_ge_floor=False)
    model = calc(data=data)
    pd.testing.assert_series_equal(model._groups_df.loc[4], baseline._groups_df.loc[4])
    _, matrix, equations, variables = model.SPPR_symbolic(TE_option='GE', diet_import_option='as_DC')
    ok, _, counted = model.is_sppr_balanced(matrix, (equations, variables))
    assert ok
    model.external_mortality_export.loc[3] -= model.ge_floor_export[3]
    ok, _, omitted = model.is_sppr_balanced(matrix, (equations, variables))
    assert not ok
    assert counted - omitted == pytest.approx(matrix.sum(axis=1)[3])


def test_ge_floor_keeps_preexisting_production_residual_visible():
    data = low_ge_state()
    data['_groups_df'].loc[3, 'biomass_accum'] = .5
    baseline = calc(data=data, use_ge_floor=False)
    model = calc(data=data)
    for calculator in (baseline, model):
        ok, production, _ = calculator.is_model_balanced()
        assert not ok
        assert production[3] - calculator.p[3] == pytest.approx(.5)


def test_ge_floor_landing_at_ee_cutoff_does_not_trigger_ee_stage():
    model = calc(data=low_ge_state(production=2.7 / .98, ee=.02))
    assert model.ge_floor_export[3] > 0
    assert model.EE_before_floor[3] == pytest.approx(.1)
    assert not model.ee_floor_ledger.loc[3, 'applied']
    assert model.ee_floor_ledger.loc[3, 'external_mortality_export'] == 0.


def test_ge_and_ee_overrides_rebuild_in_order_without_accumulating_export():
    model = calc(data=low_ge_state(production=2.9))
    assert model.EE_before_floor[3] == pytest.approx(1 - 2.9 / 3)
    assert model.EE[3] == .1
    assert model.ge_floor_export[3] == pytest.approx(.1)
    assert model.ee_floor_ledger.loc[3, 'external_mortality_export'] == pytest.approx(.2)
    assert model.M0[3] == pytest.approx(2.7)
    assert model.growth[3] == 0.
    assert model.is_model_balanced()[0]
    sppr = model.SPPR_new()[0]
    assert model.is_sppr_balanced(sppr)[0]
    restored = PPRCalculator.from_dict(copy.deepcopy(model.__dict__))
    pd.testing.assert_frame_equal(restored.get_groups_df(), model.get_groups_df())
    restored.apply_ee_floor()
    restored.apply_ge_floor()
    assert restored.external_mortality_export[3] == pytest.approx(.3)

    off = PPRCalculator.from_dict(restored.__dict__, use_ge_floor=False)
    assert off.p[3] == 2.9
    assert off.EE[3] == .1
    assert off.external_mortality_export[3] == pytest.approx(.29)
    assert off.ge_floor_export.eq(0.).all()
    no_ee = PPRCalculator.from_dict(restored.__dict__, use_ee_floor=False)
    assert no_ee.p[3] == 3.
    assert no_ee.M0[3] == 2.9
    assert no_ee.external_mortality_export[3] == pytest.approx(.1)
    no_ee.apply_ee_floor()
    assert no_ee.external_mortality_export[3] == pytest.approx(.3)

    reloaded = PPRCalculator.from_dict(restored.__dict__, normalize_DC=False)
    pd.testing.assert_series_equal(reloaded.external_mortality_export,
                                   restored.external_mortality_export)
    pd.testing.assert_series_equal(reloaded.p, restored.p)


def test_legacy_completed_state_has_no_implicit_ge_floor():
    base = calc(data=low_ge_state(), use_ge_floor=False)
    legacy = {key: value for key, value in base.__dict__.items() if 'ge_floor' not in key}
    legacy['_initialization_settings'] = {
        k: v for k, v in base._initialization_settings.items() if 'ge_floor' not in k}
    legacy['_ee_floor_base'] = {k: v for k, v in base._ee_floor_base.items()
                                if k != 'external_mortality_export'}
    for data in (legacy, {k: v for k, v in legacy.items() if k != '_ee_floor_base'}):
        restored = PPRCalculator.from_dict(data)
        pd.testing.assert_frame_equal(restored.get_groups_df(), base.get_groups_df())
        pd.testing.assert_series_equal(restored.external_mortality_export,
                                       base.external_mortality_export)
    on = PPRCalculator.from_dict(legacy, use_ge_floor=True)
    assert on.external_mortality_export[3] == 1.
    without_base = {k: v for k, v in legacy.items() if k != '_ee_floor_base'}
    with pytest.raises(ValueError, match='without the pre-EE-floor state'):
        PPRCalculator.from_dict(without_base, use_ge_floor=True)


def test_file_and_modeldata_constructors_default_to_ge_floor(monkeypatch):
    from create_PPRS_excel import load_model

    data = low_ge_state()
    source = ModelData.__new__(ModelData)
    source.groups_data, source.DC, source.det_fate = data['_groups_df'], data['_DC'], data['_det_fate']
    source.seq2name, source.name2seq = data['seq2name'], data['name2seq']
    source.model_name, source.model_year = 'Example', 2026
    monkeypatch.setattr(ModelData, '__init__', lambda self, path: vars(self).update(vars(source)))
    assert PPRCalculator('model.json').p[3] == 3.
    assert PPRCalculator.from_modeldata(source).p[3] == 3.
    assert PPRCalculator('model.json', use_ge_floor=False).p[3] == 2.
    assert PPRCalculator.from_modeldata(source, use_ge_floor=False).p[3] == 2.
    assert load_model('model.json')[0].p[3] == 3.
    assert load_model('model.json', use_ge_floor=False)[0].p[3] == 2.


def test_lossless_runtime_export_preserves_both_contributions_and_pre_ge_state():
    from create_PPRS_excel import build_groups_table
    from tools.scientific_helpers.sppr.audited_runtime import decode_lossless, _validate_state
    from tools.scientific_helpers.sppr.method_coverage import _runtime

    model = calc(data=low_ge_state(production=2.9))
    saved = _validate_state(decode_lossless(_runtime(model)))
    groups = build_groups_table(model)
    assert groups.loc[3, 'ge_floor_export'] == pytest.approx(.1)
    assert groups.loc[3, 'external_mortality_export'] == pytest.approx(.3)
    for field in ('ge_floor', 'ge_floor_export', 'external_mortality_export', '_ge_floor_base'):
        with pytest.raises(ValueError, match='Completed GE-floor runtime missing'):
            _validate_state({name: value for name, value in saved.items() if name != field})
    with pytest.raises(ValueError, match='ge_floor_export axes'):
        _validate_state({**saved, 'ge_floor_export': saved['ge_floor_export'].iloc[1:]})
    with pytest.raises(ValueError, match='inconsistent combined external export'):
        _validate_state({**saved, 'external_mortality_export': saved['external_mortality_export'] * 0.})
    restored = PPRCalculator.from_dict(saved)
    pd.testing.assert_frame_equal(restored.get_groups_df(), model.get_groups_df())
    assert restored.ge_floor_export[3] == pytest.approx(.1)
    assert restored.ee_floor_ledger.loc[3, 'external_mortality_export'] == pytest.approx(.2)
    assert restored.n_groups == model.n_groups
    pd.testing.assert_frame_equal(restored.SPPR_new()[0], model.SPPR_new()[0])
    assert restored.balance_model().external_mortality_export[3] == pytest.approx(.3)
    incomplete = {**saved, '_ee_floor_base': {k: v for k, v in saved['_ee_floor_base'].items()
                                             if k != 'external_mortality_export'}}
    with pytest.raises(ValueError, match='without a GE-first baseline'):
        PPRCalculator.from_dict(incomplete, use_ge_floor=False)
    restored.apply_ge_floor(False)
    assert restored.external_mortality_export[3] == pytest.approx(.29)
    assert restored.is_model_balanced()[0]


def test_at_floor_keeps_exact_baseline_and_invalid_configuration_is_rejected():
    model = calc(data=low_ge_state(production=3.))
    assert model.ge_floor_export.eq(0.).all()
    with pytest.raises(ValueError, match='use_ge_floor'):
        calc(use_ge_floor='False')
    with pytest.raises(ValueError, match='ge_floor'):
        calc(use_ge_floor=False, ge_floor=float('nan'))
