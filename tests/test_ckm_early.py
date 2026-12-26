"""Offline checks for the original CKM inputs and the two partial updates."""
from math import hypot
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import ckm_early as ckm


@pytest.fixture(scope='module')
def archive():
    return ckm.read()


def test_source_scope_and_reused_material(archive):
    sources = {r['key']: r for r in ckm.sources()}
    assert set(archive['history']) == {*range(1980, 1996, 2), *range(1995, 2008)}
    for year in archive['screen'].keys() | archive['history'].keys():
        source = sources[f'ckm{year}']
        assert source['url'].startswith('https://pdg.lbl.gov/')
        assert len(source['sha256']) == 64
    assert sources['ckm2002']['url'] == sources['ckm2003']['url']
    assert sources['ckm2004']['sha256'] == sources['ckm2005']['sha256']
    assert sources['kl2004']['sha256'] != sources['kl2005']['sha256']


def test_exclude_early_limits_and_constraints(archive):
    history = archive['history']
    for year in (1980, 1982, 1984, 1986, 1988):
        with pytest.raises(ValueError):
            ckm.direct(history[year])
    assert ckm.direct(history[1990])[0] == pytest.approx(.9744**2+.2205**2+(.044*.09)**2)
    assert ckm.direct(history[2004])[0] == pytest.approx(.9966999089, abs=1e-10)
    for year in (2006, 2007):
        row = history[year]
        central, error = ckm.direct(row | {'fit': None})
        assert [round(central, 4), round(error, 4)] == row['test']
    assert ckm.neutron_mix(history[2002])[1][0] > ckm.neutron_mix(history[2004])[1][1]


def test_two_rate_comparisons(archive):
    kl = archive['kl']
    # The 2005-only update can be assessed without any 2006 input.
    required, observed, total = ckm.rate_only(
        archive['history'][2004], kl[2004]['electron'][0], kl[2005]['electron'][0])
    assert observed < required
    assert total == pytest.approx(.9988295089, abs=1e-10)
    # Independent reference for the fixed 2006 convention. Units on page
    # 4 of the listings differ by a factor ten from specialist Table 2.
    for year, pull in ((2004, 2.409), (2005, .887), (2006, .505)):
        _, value, sigma = ckm.replay_kaon(archive, year)
        assert (1-value)/sigma == pytest.approx(pull, abs=.001)
    assert ckm.displacement(kl[2004]['ratio'], kl[2006]['ratio']) == pytest.approx(.0342/.0122)
    assert ckm.displacement(kl[2004]['electron'], kl[2006]['electron']) == pytest.approx(3.5)
    assert ckm.branch_lifetime(archive, 2004, 2006) == pytest.approx((.002152289, .000636538))
    spec = archive['specialist_kl']
    for mode in ('electron', 'muon'):
        _, (low, high) = ckm.implied_tau(spec, mode)
        assert spec['tau'][0]+.005 < low < high < spec['tau'][0]+spec['tau'][1]


def test_nuclear_updates(archive):
    spec = archive['specialist']
    means = []
    for year in spec:
        mean, error = ckm.nuclear_mean(spec, year, year, year)
        means.append(mean)
        assert round(mean, 5) == spec[year]['d'][0]
        # Only the first error is averaged. Use its published precision
        # before combining with the two common terms.
        assert round(hypot(round(error, 5), *spec[year]['common']), 5) == spec[year]['d'][1]
    orders = list(ckm.split_nuclear(spec))
    assert len(orders) == 6
    assert all(sum(x) == pytest.approx(means[1]-means[0]) for x in orders)
    assert min(x[1] for x in orders) > .000324
    assert ckm.correction_floor(spec, 287)
    # The separate rounding box does not certify 288 millionths.
    assert not ckm.correction_floor(spec, 288)
    assert ckm.correction_ratio(spec, '10C', 1) < 1 < ckm.correction_ratio(spec, '54Co', -1)
