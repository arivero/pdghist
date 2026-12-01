"""Numerical checks of the inverse branch, decay-rate normalization and covariance."""
import math
import sys
from pathlib import Path

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import pion_decay_vud as pion


@pytest.mark.parametrize("r", [1.01, 20.0, 53.94, 70.0])
def test_inverse_charge_constraints_and_slope(r):
    # Solve the charge trace with fixed square-root sum by direct bisection,
    # independent of the script's rationalized quadratic and its derivative.
    t = math.sqrt(r)
    lo, hi = 0, 3 / (1 + 2*t)
    for _ in range(60):
        b = (lo + hi) / 2
        s, d = t*b, 3 - (1+t)*b
        if d*d + s*s + b*b > 6:
            lo = b
        else:
            hi = b
    trace = 1883.099374
    value, slope = pion.predicted_decay_constant(r, trace)
    assert value == pytest.approx((trace / 3) * (d*s*b)**(2/3))
    step = 1e-5 * r
    numerical = (pion.predicted_decay_constant(r+step, trace)[0]
                 - pion.predicted_decay_constant(r-step, trace)[0]) / (2*step)
    assert slope == pytest.approx(numerical, rel=5e-7)


def test_published_width_and_edition_calibrations():
    data = yaml.safe_load((pion.DATA / "pion_decay_calibration.yaml").read_text())
    muon = pion.measurement(pion.load_edition(2026), "muon_mass")[0] * 1000
    product = pion.product_from_rate(data["pion_rate"], muon, pion.CONSTANTS[2026][0][0])
    assert round(product, 2) == 127.13
    for row in data["history"]:
        edition = dict(zip(data["history_columns"], row))
        assert round(edition["product"] / edition["beta"], 2) == edition["printed_fpi"]


def test_scale_covariance_limits():
    # A fully shared input of equal magnitude can cancel or double in a
    # difference. Zero shared uncertainty recovers independent propagation.
    all_errors, scale_only = pion.residual_errors(1, 1, [0], 0, 1)
    assert scale_only == pytest.approx([0, 2])
    assert all_errors == pytest.approx([math.sqrt(2), 0, 2])
    _, no_shared = pion.residual_errors(1, 1, [0], 0, 0)
    assert no_shared == pytest.approx([math.sqrt(2), math.sqrt(2)])
