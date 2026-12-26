"""Replay pre-2008 CKM observations without imposing row unitarity.

All values have source locators in data/ckm_early.yaml and
data/ckm_early_sources.csv. No PDF, network or later PDG input is
required for the calculations. See ckm-early.md for interpretation.
"""
import argparse
import csv
from fractions import Fraction
from hashlib import sha256
from itertools import permutations
from math import fsum, hypot, isqrt, pi, sqrt
from pathlib import Path

import yaml


DATA = Path(__file__).resolve().parents[1] / 'data'
PPM = 10**6


def read():
    return yaml.safe_load((DATA / 'ckm_early.yaml').read_text())


def sources():
    with (DATA / 'ckm_early_sources.csv').open() as stream:
        return list(csv.DictReader(stream))


def verify(directory):
    """Check original bytes supplied separately. Does not verify transcription."""
    for row in sources():
        digest = sha256()
        with (directory / row['file']).open('rb') as source:
            for block in iter(lambda: source.read(1024*1024), b''):
                digest.update(block)
        if digest.hexdigest() != row['sha256']:
            raise ValueError(f"source changed: {row['key']}")


def direct(row):
    """Direct central sum and first-order independent-input diagnostic."""
    d, dd = row['d']
    s, ds = row['s']
    if row['status'] == 'ratio':
        r, dr = row['r']
        c, dc = row['c']
        b, db = r*c, hypot(c*dr, r*dc)
    elif row['status'] == 'magnitude':
        b, db = row['b']
    else:
        raise ValueError('the early entry supplies no independent point estimate for b')
    return d*d+s*s+b*b, 2*hypot(d*dd, s*ds, b*db)


def rate_only(base, old_rate, new_rate):
    """Conditional rescaling of the old s². No later calibration is used."""
    d, s, b = (base[key][0] for key in ('d', 's', 'b'))
    required = (1-d*d-b*b)/(s*s)
    ratio = new_rate/old_rate
    return required, ratio, d*d+b*b+s*s*ratio


def neutron_mix(row):
    """Effective weight of the neutron estimate and a spread sensitivity.

    The interval uses half a last digit on each of the three printed centres.
    The second calculation treats the sum of the two nuclear error widths
    as a scale. It is not a likelihood for the 2002 flat component.
    """
    a, sa = row['nuclear']
    n, sn = row['neutron']
    m = row['d'][0]
    if not n < m < a:
        raise ValueError('mean outside the two inputs')
    w = (a-m)/(a-n)
    width = 0.0001/(a-n)
    sa += row.get('nuclear_extra_flat', 0)
    fraction = sa**2/(sa**2+sn**2)
    return w, (w-width, w+width), (a+fraction*(n-a), sa*sn/hypot(sa, sn))


def factor(calibration, mode):
    """|Vus|^2 per 10^8/s of KL partial width at the 2006 normalization."""
    p = calibration
    return (192*pi**3*p['hbar'][0]*1e8 /
            (p['GF'][0]**2*p['mK'][0]**5*p['SEW']*(1+p[mode]['delta'][0]) *
             p['f'][0]**2*p[mode]['I'][0]))


def replay_kaon(data, year, mode='electron'):
    """Vus, S and independent-input error, with d and b fixed to the 2004 row."""
    p = data['calibration']
    d, dd = data['history'][2004]['d']
    b, db = data['history'][2004]['b']
    width, dw = data['kl'][year][mode]
    s2 = factor(p, mode)*width
    delta, err = p[mode]['delta']
    I, dI = p[mode]['I']
    rel = [power*p[key][1]/p[key][0] for key, power in
           [('GF', 2), ('hbar', 1), ('mK', 5), ('f', 2)]]
    ds2 = s2*hypot(dw/width, err/(1+delta), dI/I, *rel)
    return sqrt(s2), d*d+s2+b*b, hypot(2*d*dd, 2*b*db, ds2)


def branch_lifetime(data, first, last, mode='electron'):
    """Alternative reconstruction via B and tau. Symmetric product split."""
    old, new = (data['kl'][year] for year in (first, last))
    key = {'electron': 'be', 'muon': 'bm'}[mode]
    b0, b1 = old[key][0], new[key][0]
    g0, g1 = 10/old['tau'][0], 10/new['tau'][0]  # 10^8/s
    k = factor(data['calibration'], mode)
    return k*(b1-b0)*(g0+g1)/2, k*(g1-g0)*(b0+b1)/2


def displacement(first, last):
    """Minimum shift in standard errors over all cross-edition correlations."""
    return abs(last[0]-first[0])/(first[1]+last[1])


def implied_tau(row, mode):
    """Lifetime (ns) from specialist Table 2, rates in 10^7/s.

    Also enclose the possible ratio allowing half a printed digit in each
    central value. This is a rounding test, not an experimental error.
    """
    b = row[{'electron': 'be', 'muon': 'bm'}[mode]][0]
    rate = row[mode][0]
    h = .00005
    return 100*b/rate, (100*(b-h)/(rate+h), 100*(b+h)/(rate-h))


def nuclear_mean(specialist, ft_year, correction_year, weights_year):
    """Recombine ft, effective total correction and inverse-variance weights."""
    ft, corr, w = [specialist[y]['nuclei'] for y in (ft_year, correction_year, weights_year)]
    if not ft.keys() == corr.keys() == w.keys():
        raise ValueError('the comparison requires the same nuclear transitions')
    weights = {k: row[3]**-2 for k, row in w.items()}
    norm = fsum(weights.values())
    mean = fsum(weights[k]*corr[k][2]*sqrt(corr[k][0]/ft[k][0]) for k in w)/norm
    return mean, 1/sqrt(norm)


def correction_ratio(specialist, nucleus, side=0):
    """Ratio of ft*d², 2007 over 2006. Use -1/+1 for rounding endpoints."""
    def product(year, sign):
        f, _, d, _ = specialist[year]['nuclei'][nucleus]
        # Integer half-digit ticks, common units cancel in the ratio.
        return (round(20*f)+sign)*(round(200000*d)+sign)**2

    return Fraction(product(2007, side), product(2006, -side))


def split_nuclear(specialist):
    """Individual contributions for all six orders, always in (ft, RC, weight) order."""
    for order in permutations(range(3)):
        years = [2006]*3
        shifts = [0.]*3
        previous = nuclear_mean(specialist, *years)[0]
        for i in order:
            years[i] = 2007
            now = nuclear_mean(specialist, *years)[0]
            shifts[i] = now-previous
            previous = now
        yield tuple(shifts)


def correction_floor(specialist, threshold=287):
    """Prove a lower bound in millionths for all update orders and roundings.

    Use integer ticks of 0.05 s in ft and 0.5e-5 in d and its first error.
    Centre ticks are even. For each endpoint setting of ft and the weights,
    minimize the signed numerator of (weighted correction - threshold).
    """
    scale = 10**12

    def sqrt_down(n, d):
        return Fraction(isqrt(n*scale**2//d), scale)

    old, new = specialist[2006]['nuclei'], specialist[2007]['nuclei']
    for ft_old in (True, False):
        for weights in (old, new):
            bound = Fraction(0)
            for k, (f0, _, d0, _) in old.items():
                f1, _, d1, _ = new[k]
                high_f0, low_f1 = round(20*f0)+1, round(20*f1)-1
                high_d0, low_d1 = round(200000*d0)+1, round(200000*d1)-1
                if ft_old:
                    shift = low_d1*sqrt_down(low_f1, high_f0)-high_d0
                else:
                    shift = low_d1-high_d0*(sqrt_down(high_f0, low_f1)+Fraction(1, scale))
                margin = 5*shift-threshold
                error_ticks = round(200000*weights[k][3])
                bound += margin/(error_ticks+(1 if margin >= 0 else -1))**2
            if bound <= 0:
                return False
    return True


def report(data):
    print('Edition   status      S or d²+s²    diagnostic error (point rows only)')
    for year, row in data['history'].items():
        if row['status'] in ('ratio', 'magnitude'):
            value, error = direct(row)
            result = f'{value:.10f}    {error:.8f}'
        else:
            result = f"{row['d'][0]**2+row['s'][0]**2:.10f}    partial"
        print(f"{year}   {row['status']:11s} {result}")
    for year in (2002, 2004):
        print('neutron weight, rounding range, model mean/error', year, neutron_mix(data['history'][year]))

    kl = data['kl']
    print('2004 to 2005, required and observed rate ratios, rescaled S',
          rate_only(data['history'][2004], kl[2004]['electron'][0], kl[2005]['electron'][0]))
    print('KL electron and muon, 2006 calibration, 2004 d and b')
    for year in kl:
        print(year, *[replay_kaon(data, year, mode) for mode in ('electron', 'muon')])
    for key in ('electron', 'muon', 'ratio'):
        print('minimum standardized displacement 2004 to 2006', key, displacement(kl[2004][key], kl[2006][key]))
    for key in ('electron', 'muon'):
        print('B and lifetime contributions in millionths', key, *(PPM*x for x in branch_lifetime(data, 2004, 2006, key)))
        print('specialist lifetime from Table 2, ns', key, implied_tau(data['specialist_kl'], key))
    p = data['calibration']
    print('predicted mu/e', factor(p, 'electron')/factor(p, 'muon'))
    spec = data['specialist']
    for year in spec:
        print('nuclear mean, first error', year, nuclear_mean(spec, year, year, year))
    print('specialist shifts in d² and s², millionths',
          *(PPM*(spec[2007][k][0]**2-spec[2006][k][0]**2) for k in ('d', 's')))
    print('Nuclear update contributions (millionths) from ft, total correction, weights')
    for changes in zip(*split_nuclear(spec)):
        print('mean, min, max', *(PPM*v for v in (fsum(changes)/len(changes), min(changes), max(changes))))
    print('correction above 287 millionths allowing rounding:', correction_floor(spec))
    print('54Co / 10C correction double ratio, lower bound, centre, upper bound',
          *(float(correction_ratio(spec, '54Co', k)/correction_ratio(spec, '10C', -k))
            for k in (-1, 0, 1)))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', type=Path, help='directory of originals named as in ckm_early_sources.csv')
    args = parser.parse_args()
    if args.verify:
        verify(args.verify)
    report(read())
