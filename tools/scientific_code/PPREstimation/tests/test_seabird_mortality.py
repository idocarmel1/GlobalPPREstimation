"""Seabird mortality exports retain egestion and close the physical budget."""
import copy

import numpy as np
import pytest

from test_ee_floor import calc, state


@pytest.mark.parametrize('pools', [1, 2])
def test_seabird_mortality_routes_only_egestion(pools):
    original = calc(data=state(pools=pools, fate=.6))
    model = copy.deepcopy(original).apply_seabird_mortality_routing([3])
    det = model.get_DET_seq()
    assert model.M0[3] == original.M0[3]
    assert model.egestion[3] == original.egestion[3]
    assert model.external_mortality_export[3] == pytest.approx(10.)
    assert model.det_export[3] == pytest.approx(8.)
    assert model.external_mortality_export[3] + model.det_export[3] == pytest.approx(18.)
    np.testing.assert_allclose(model.get_Z().loc[det, 3], [12. / pools] * pools)
    np.testing.assert_allclose(model.q.loc[det], original.q.loc[det] - 5.4 / pools)
    assert model.is_model_balanced()[0]
    for option in ('GE', 'TE', 'With Egestion'):
        sppr, _, _ = model.SPPR_new(TE_option=option)
        assert model.is_sppr_balanced(sppr, TE_option=option)[0]


def test_seabird_mortality_survives_restoration_and_floor_changes():
    from PPRCalculator import PPRCalculator

    model = calc().apply_seabird_mortality_routing([3])
    restored = PPRCalculator.from_dict(vars(model))
    np.testing.assert_equal(restored.get_Z().to_numpy(), model.get_Z().to_numpy())
    restored.apply_ee_floor(False)
    assert restored.M0[3] == 10.
    assert restored.external_mortality_export[3] == 10.
    assert restored.get_Z().loc[restored.get_DET_seq()[0], 3] == 20.
    restored.apply_ee_floor(True)
    np.testing.assert_equal(restored.get_Z().to_numpy(), model.get_Z().to_numpy())
    assert restored.external_mortality_export[3] == model.external_mortality_export[3]


def test_seabird_route_is_used_by_symbolic_and_sampled_solvers(monkeypatch):
    from PPRCalculator import PPRCalculator

    model = calc(data=state(fate=.6)).apply_seabird_mortality_routing([3])
    det = model.get_DET_seq()[0]
    original = PPRCalculator.SPPR_new
    calls = []

    def assert_sample_route(self, *args, **kwargs):
        calls.append(kwargs.get('TE') is not None)
        assert self._m0_to_detritus().loc[3] == 0.
        assert self.get_Z().loc[det, 3] == 12.
        return original(self, *args, **kwargs)

    for option in ('GE', 'TE', 'With Egestion'):
        _, symbolic, _, _ = model.SPPR_symbolic(TE_option=option, diet_import_option='as_PP')
        assert model.is_sppr_balanced(symbolic, TE_option=option)[0]
    monkeypatch.setattr(PPRCalculator, 'SPPR_new', assert_sample_route)
    for option in ('GE', 'TE'):
        model.monte_carlo_SPPR(n_samples=3, TE_option=option, kind='new', silent=True)
    assert calls.count(True) == 6
