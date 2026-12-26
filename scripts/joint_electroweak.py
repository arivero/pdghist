"""Replay the two registrations using the PDG display rows and shared input shifts.

Units in the statistical calculation are MeV and millionths of sin^2(theta_eff).
See ../joint-electroweak.md for the pinned formulae, editions and assumptions.
"""
from math import hypot, log, pi, sqrt
from pathlib import Path
import yaml

from extract_db import parse_value_text

DATA = Path(__file__).resolve().parents[1] / 'data'
ROWS = dict(mw='W_mass', gw='W_width', mz='Z_mass', gz='Z_width',
            angle='sin2_theta_eff', mt='t_quark_mass', mh='H_mass')
# Inputs other than the PDG rows. Last three entries are additive theory errors.
EXTRA = dict(alpha_s=(.1177, .0010), had=(.02766, .00010),
             missing_w=(0., .004), interp_w=(0., .0005), missing_s=(0., .000043))
GF = 1.1663787e-5
LEPTON = .031497687


def read_rows(year=2026):
    data = yaml.safe_load((DATA / str(year) / "summary.yaml").read_text())
    assert data['edition'] == year
    result = {}
    for key, name in ROWS.items():
        row = data['quantities'][name]
        central, up, down = parse_value_text(row['value_text'])
        if up != down or not up or row['unit'] != ('' if key == 'angle' else 'GeV'):
            raise ValueError(f'Check {year} {name} conventions')
        result[key] = (central, up)
    return result | EXTRA


def pole(m, width):
    return m / hypot(1, width/m)


def width(m, mz, alpha_s):
    # Same perturbative width map at both ends of the mass-ratio comparison.
    b0, b1 = 23/(12*pi), 58/(24*pi*pi)
    d = 1+b0*alpha_s*log((m/mz)**2)
    a = alpha_s/d
    a *= 1-b1/b0*a*log(d)
    return 3*GF*m**3/(2*sqrt(2)*pi)*(1+2*a/(3*pi))


def sm_fits(p):
    # Awramik et al. hep-ph/0311148, heavy-Higgs branch; Dubovyk et al.
    # 1906.08815 Eq. (3.6), Table 3. Reordered here by nuisance parameter.
    mz, mt, mh = p['mz'], p['mt'], p['mh']
    da = p['had']+LEPTON
    h, H, t = log(mh/100), (mh/100)**2, (mt/174.3)**2-1
    w = (80.3779 - .05263*h - .010239*h*h + .000954*h**4 - .000054*(H-1)
         + (.5252 - .0700*t - .004102*h + .000111*H)*t
         - 1.077*(da/.05907-1) - .0774*(p['alpha_s']/.119-1)
         + 115*(mz/91.1875-1) + p['missing_w'] + p['interp_w'])
    h, t = log(mh/125.7), (mt/173.2)**2-1
    s = (2314.64 + 4.616*h + .539*h*h - .0737*h**4 + 206*(da/.059-1)
         + t*(-25.71 + 4*t + .288*h)
         + (3.88-6.49*t)*(p['alpha_s']/.1184-1) - 6560*(mz/91.1876-1))
    return w, 1e-4*s+p['missing_s']


def predictions(p, model, convention='pole'):
    w, s = sm_fits(p)
    if model == 'SM':
        bw = w
        bar = w-width(w, p['mz'], p['alpha_s'])**2/(2*w)
    elif model == 'dV':
        root = lambda j: (sqrt(j*j+4*j)-j)/2
        bar = pole(p['mz'], p['gz'])*sqrt(root(.75)/root(2))
        bw = bar+width(bar, p['mz'], p['alpha_s'])**2/(2*bar)
        s *= (w/bw)**2
    else:
        raise ValueError('unknown model')
    return {'pole': bar, 'BW': bw}[convention], s


def residual(p, model, convention='pole'):
    w, s = predictions(p, model, convention)
    obs = pole(p['mw'],p['gw']) if convention == 'pole' else p['mw']
    return 1e3*(obs-w), 1e6*(p['angle']-s)


def sensitivities(rows, model, convention='pole', step=.001):
    p = {k:v for k,(v,_) in rows.items()}
    response = {}
    for name, (value, sigma) in rows.items():
        plus, minus = [residual(p | {name: value + f*step*sigma}, model, convention)
                       for f in (1, -1)]
        response[name] = tuple((hi-lo)/(2*step) for hi,lo in zip(plus,minus))
    return residual(p,model,convention), response


def covariance(columns, pairs=()):
    """Sum shared outer products, with optional disjoint correlated pairs."""
    a = sum(x*x for x,y in columns.values())
    b = sum(x*y for x,y in columns.values())
    d = sum(y*y for x,y in columns.values())
    used = set()
    for i, j, rho in pairs:
        if i == j or i in used or j in used or not -1 <= rho <= 1:
            raise ValueError('need disjoint correlation pairs in [-1,1]')
        used.update((i,j))
        x,y = columns[i]
        u,v = columns[j]
        a += 2*rho*x*u
        b += rho*(x*v+y*u)
        d += 2*rho*y*v
    return a,b,d


def score(r, C):
    """Report one rank for a consistent exact duplicate, reject contradictory data."""
    x,y = r
    a,b,d = C
    if a <= 0 or d <= 0:
        raise ValueError('positive marginal variances required')
    h = d-b*b/a
    if h < -1e-12*d:
        raise ValueError('indefinite covariance')
    innovation = y-b*x/a
    z = x/sqrt(a)
    if h <= 1e-12*d:
        if abs(innovation) > 1e-9*sqrt(d):
            raise ValueError('inconsistent deterministic relation')
        return dict(rank=1, mass=z, conditional=None, added=0., total=z*z)
    u = innovation/sqrt(h)
    return dict(rank=2, mass=z, conditional=u, added=u*u, total=z*z+u*u)


def compare(rows, convention='pole', pairs=(), verbose=False):
    """Twice the change in log likelihood for dV relative to SM, Gaussian scenario."""
    terms = {}
    for model in ('dV','SM'):
        r, jac = sensitivities(rows, model, convention)
        a,b,d = C = covariance(jac, pairs)
        stats = score(r,C)
        if stats['rank'] != 2:
            raise ValueError('likelihood comparison requires a nonsingular joint law')
        terms[model] = (stats['mass']**2+log(a), stats['added']+log(d-b*b/a))
        if verbose:
            print(model, 'r', r, 'C11,12,22', C, 'rho', b/sqrt(a*d))
            print('  conditional SD',sqrt(d-b*b/a), 'scores',stats)
            print('  zero conditional at residual rho', (r[1]/sqrt(d))/stats['mass'])
    return tuple(s-v for s,v in zip(terms['SM'], terms['dV']))


def forecast(rows):
    """Two conditional centres at the observed W, for independent input errors."""
    centre, floors = [], []
    for model in ('dV','SM'):
        (x,y), jac = sensitivities(rows,model)
        a,b,d = covariance(jac)
        centre.append(1e6*rows['angle'][0]-y + b*x/a)
        floors.append(sqrt(d-b*b/a-jac['angle'][1]**2))
    return centre, floors


def main():
    rows = read_rows()
    p = {k:v for k,(v,_) in rows.items()}
    for key in ('dV','SM'):
        print(key, 'pole', predictions(p,key), 'BW', predictions(p,key,'BW'))
        _,jac = sensitivities(rows,key)
        for k, (a,b) in jac.items():
            print(f'{k:12s} {a:9.5f} {b:9.5f}')
    for convention in ('pole','BW'):
        contributions = compare(rows,convention,verbose=True)
        print(convention, '2 log(Ldv/Lsm) mass, conditional, total',*contributions,sum(contributions))
    centers, floors = forecast(rows)
    print('conditional centres and floors', centers, floors)
    print('max separation with a perfect independent angle',
          [abs(centers[0]-centers[1])/f for f in floors])
    for pair in [('mw','angle'),('missing_w','missing_s'),('mt','alpha_s'),
                 ('mz','angle'),('mw','gw')]:
        for rho in (-.5,.5):
            links = [(*pair, rho)]
            changes = compare(rows,pairs=links)
            z = []
            for model in ('dV','SM'):
                r, jac = sensitivities(rows,model)
                z.append(score(r,covariance(jac,links))['conditional'])
            print(*pair, rho,'z_cond',*z,'2 log(Ldv/Lsm) angle, total',changes[1],sum(changes))
    for year in (2025,2026):
        historic = read_rows(year)
        print(year, {k:historic[k] for k in ('mw','mz','angle')})


if __name__ == '__main__':
    main()
