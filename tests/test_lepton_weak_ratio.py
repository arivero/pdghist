"""Regression checks for the two normalizations and the pole-width propagation."""
import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import lepton_weak_ratio as lw


@pytest.mark.parametrize("relation", ["R", "alpha B/A"])
def test_w_inversion_uses_no_w_input(relation):
    records = lw.load_edition(2026)
    del records["W_mass"]
    implied, _ = lw.implied_w(records, relation, lw.CONSTANTS[2026])
    records["W_mass"] = {"unit": "GeV", "value_text": f"{implied:.12f}+-0"}
    value, _ = lw.ratio(records, relation)
    assert value == pytest.approx(1, abs=1e-12)


@pytest.mark.parametrize("relation", ["R", "alpha B/A"])
def test_pole_covariance_from_independent_finite_differences(relation):
    records = lw.load_edition(2026)
    value, errors = lw.ratio(records, relation, pole=True)
    (gf, dgf), (ainv, dainv) = lw.CONSTANTS[2026]
    measurements = [lw.measurement(records, key) for key in
                    (*lw.LEPTONS, "W_mass", "Z_mass", "W_width", "Z_width")]
    measurements += [(gf, dgf), (ainv, dainv)]
    central = [x for x, _ in measurements]

    def evaluate(me, mu, tau, mw, mz, gw, gz, fermi, alpha_inverse):
        b = math.sqrt(mz**2 / (1 + (gz/mz)**2) - mw**2 / (1 + (gw/mw)**2))
        a = (me + mu + tau) / 6
        if relation == "R":
            return tau * b * math.sqrt(math.sqrt(2) * fermi) / a
        return b / (a * alpha_inverse)

    assert value == pytest.approx(evaluate(*central), abs=1e-14)
    terms = []
    for i, (x, error) in enumerate(measurements):
        step = 1e-5 * x
        plus, minus = central.copy(), central.copy()
        plus[i] += step
        minus[i] -= step
        terms.append(abs(evaluate(*plus) - evaluate(*minus)) * error / (2 * step))
    total = sum(terms)
    assert errors == pytest.approx((math.hypot(*terms), max(0, 2 * max(terms) - total), total), rel=1e-8)
