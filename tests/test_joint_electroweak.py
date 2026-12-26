"""Shared inputs, a singular duplicate, an independent measurement and the archive."""
import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import joint_electroweak as ew


def test_known_innovations():
    # r_W=2X, r_s=3X+4Y, X=1.5 and Y=-0.5.
    C = ew.covariance(dict(x=(2.,3.),y=(0.,4.)))
    assert C == (4.,6.,25.)
    result = ew.score((3.,2.5),C)
    assert result['conditional'] == pytest.approx(-.5)
    assert result['total'] == pytest.approx(2.5)
    assert ew.covariance(dict(x=(2.,0.),y=(0.,5.)), [('x','y',.6)]) == C


def test_duplicate_is_one_observation():
    data = ew.score((3.,-6.), ew.covariance(dict(x=(2.,-4.))))
    assert data == dict(rank=1, mass=1.5, conditional=None, added=0., total=2.25)
    with pytest.raises(ValueError):
        ew.score((3.,-5.),(4.,-8.,16.))


def test_independent_observation_adds_information():
    data = ew.score((3.,-6.), ew.covariance(dict(x=(2.,0.),y=(0.,4.))))
    assert data['rank'] == 2
    assert data['added'] == pytest.approx(2.25)
    assert data['total'] == pytest.approx(4.5)


def test_invalid_covariance():
    with pytest.raises(ValueError):
        ew.score((0.,0.),(1.,1.1,1.))
    with pytest.raises(ValueError):
        ew.covariance(dict(x=(2.,0.),y=(0.,4.)),[('x','y',.4),('x','y',.5)])


def test_display_rows_and_holdouts():
    assert ew.read_rows(2025)['mw'] == (80.3692,.0133)
    assert ew.read_rows(2025)['mz'] == (91.1880,.0020)
    rows = ew.read_rows()
    assert rows['angle'] == (.23148,.00012)
    assert rows['mw'] == (80.3625,.0077)
    p = {k:v for k,(v,_) in rows.items() if k not in ('mw','gw','angle')}
    # Independently evaluated at the pinned PhysRes5 revision.
    assert ew.predictions(p,'dV','BW') == pytest.approx((80.37192454654,.231433376462),abs=1e-10)
    assert ew.predictions(p,'SM','BW') == pytest.approx((80.35510295035,.231530283470),abs=1e-10)
    assert ew.predictions(p,'SM')[0] == pytest.approx(80.32778754162,abs=1e-10)


@pytest.mark.parametrize('model', ['SM','dV'])
def test_joint_inverse_and_step_convergence(model):
    inputs = ew.read_rows()
    r, jac = ew.sensitivities(inputs,model)
    a,b,d = ew.covariance(jac)
    x,y = r
    direct = (d*x*x-2*b*x*y+a*y*y)/(a*d-b*b)
    assert direct == pytest.approx(ew.score(r,(a,b,d))['total'])
    _, fine = ew.sensitivities(inputs,model,step=.0005)
    assert ew.covariance(fine) == pytest.approx((a,b,d),rel=2e-6)
    assert jac['gw'][1] == 0
    assert ew.sensitivities(inputs,model,'BW')[1]['gw'] == (0,0)
    assert jac['missing_w'][0 if model == 'dV' else 1] == 0


def test_conditional_separation_and_likelihood():
    inputs = ew.read_rows()
    angle = ew.compare(inputs)[1]
    assert angle == pytest.approx(-.00043826, abs=1e-7)
    centers, floors = ew.forecast(inputs)
    assert centers == pytest.approx([231436.2995,231522.3242], abs=.001)
    assert all(1.51 < abs(centers[0]-centers[1])/f < 1.56 for f in floors)
    assert math.isfinite(angle)


def test_common_correlation_envelope():
    import angle_envelope as env
    rows = ew.read_rows()
    models = [env.coefficients(rows, k) for k in ('SM', 'dV')]
    # Recover the disjoint-pair calculation for two simultaneous shifts.
    for z, pairs in [
        ((0, 0, 0, 0), ()),
        ((0, .3, 0, -.7), [('angle', 'mz', .3), ('missing_w', 'missing_s', -.7)]),
        ((0, 0, -.8, 1), [('angle', 'gz', -.8), ('missing_w', 'missing_s', 1)]),
    ]:
        assert env.gain(models, z) == pytest.approx(ew.compare(rows, pairs=pairs)[1])
    with pytest.raises(ValueError):
        env.gain(models, (.8, .8, 0, 0))
    assert env.gain(models, (-.38358, -.92340, .0138, -1)) > .04869
    assert env.gain(models, (.95554535, -.29469730, .00930424, -1)) < -37.3939
    assert env.certify(models, '.04870') > 0
    assert env.certify(models[::-1], '37.3941') > 0


def test_pole_calibration_direction():
    import angle_envelope as env
    rows = ew.read_rows()
    for model in ('SM', 'dV'):
        r, jac = ew.sensitivities(rows, model)
        m = env.coefficients(rows, model)
        # One W mass correlation projects onto the pole direction.
        c = .6*jac['mw'][0]/math.hypot(jac['mw'][0], jac['gw'][0])
        g, h = env.conditional(m, (c, 0, 0, 0))
        a, b, d = ew.covariance(jac, [('angle', 'mw', .6)])
        assert g == pytest.approx(r[1]-b*r[0]/a)
        assert h == pytest.approx(d-b*b/a)
