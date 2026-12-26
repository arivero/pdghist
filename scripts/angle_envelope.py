"""Common angle calibration and missing-order correlations for issue 6.

The default mode explores the bounds with floats. --exact checks them over
rational subdivisions for the same frozen, binary64 sensitivity coefficients.
"""
from decimal import Decimal, ROUND_CEILING, localcontext
from fractions import Fraction
from math import hypot, isqrt, log, sqrt
import sys

import joint_electroweak as ew


def dot(p, z):
    return sum(a*b for a, b in zip(p, z))


def coefficients(rows, model):
    (x, y), j = ew.sensitivities(rows, model)
    a, b, d = ew.covariance(j)
    _, bt, dt = ew.covariance(j, [('missing_w', 'missing_s', 1.)])
    s = j['angle'][1]
    # The standardized pole observation combines the W mass and width.
    p = (s*hypot(j['mw'][0], j['gw'][0]), s*j['mz'][0], s*j['gz'][0], bt-b)
    q = (0, 2*s*j['mz'][1], 2*s*j['gz'][1], dt-d)
    return (x, y, a, b, d, *p, *q)


def conditional(model, z):
    x, y, a, b, d, *slopes = model
    b += dot(slopes[:4], z)
    d += dot(slopes[4:], z)
    return y-x*b/a, d-b*b/a


def gain(models, z):
    if dot(z[:3], z[:3]) > 1 or abs(z[3]) > 1:
        raise ValueError('infeasible common correlation vector')
    (s, w), (v, h) = [conditional(m, z) for m in models]
    return s*s/w-v*v/h+log(w/h)


def log_upper(x):
    if isinstance(x, Fraction):
        # The division rounds upward. Decimal.ln rounds to nearest, so
        # the next larger representable number bounds the exact log.
        with localcontext() as ctx:
            ctx.prec = 22
            ctx.rounding = ROUND_CEILING
            u = Decimal(x.numerator)/Decimal(x.denominator)
            return Fraction(u.ln().next_plus())
    return log(x)


def norm_upper(p):
    u = dot(p, p)
    if isinstance(u, Fraction):
        scale = 10**12
        return Fraction(1+isqrt(u.numerator*scale**2//u.denominator), scale)
    return sqrt(u)


def local_bounds(model, mid, radii):
    """Value at centre, gradient centre and gradient radii over the box."""
    x, y, a, b, d, *slopes = model
    p, q = slopes[:4], slopes[4:]
    b += dot(p, mid)
    d += dot(q, mid)
    db, dd = [dot(map(abs, u), radii) for u in (p, q)]
    lo = d-dd-(abs(b)+db)**2/a
    if lo <= 0:
        return None
    hi = d+dd-max(abs(b)-db, 0)**2/a
    h, g = d-b*b/a, y-x*b/a
    dg = abs(x)*db/a
    # Derivative in d is 1/h - (g/h)^2.
    left = 1/hi-((abs(g)+dg)/lo)**2
    right = 1/lo-(max(abs(g)-dg, 0)/hi)**2
    wd, ed = (left+right)/2, (right-left)/2
    # Derivative in b is -2/a times (x*g/h + b*derivative_in_d).
    mean, dev = (1/lo+1/hi)/2, (1/lo-1/hi)/2
    wb = -2*(x*g*mean+b*wd)/a
    eb = 2*(abs(x)*(abs(g)*dev+dg/lo)+abs(b)*ed+db*(abs(wd)+ed))/a
    gradient = [wb*i+wd*j for i, j in zip(p, q)]
    error = [eb*abs(i)+ed*abs(j) for i, j in zip(p, q)]
    return g*g/h, h, gradient, error


def certify(models, target, exact=False, pole_limit="1"):
    """Prove gain < target. Reverse the models for a lower bound."""
    if exact:
        models = [tuple(map(Fraction, m)) for m in models]
    number = Fraction if exact else float
    target = number(target)
    stack = [([number(0)]*4, [number(pole_limit)] + [number(1)]*3)]
    boxes = 0
    while stack:
        mid, r = stack.pop()
        boxes += 1
        if sum(max(0, abs(x)-s)**2 for x, s in zip(mid[:3], r[:3])) > 1:
            continue
        first, second = [local_bounds(m, mid, r) for m in models]
        if first is None or second is None:
            weights = [u*v for u, v in zip(r, (100, 45, 1, 30))]
        else:
            c = first[0]-second[0]+log_upper(first[1]/second[1])
            p = [a-b for a, b in zip(first[2], second[2])]
            e = [a+b for a, b in zip(first[3], second[3])]
            box = dot(map(abs, p), r)
            ball = norm_upper(p[:3])-dot(p[:3], mid[:3])+abs(p[3])*r[3]
            if c+min(box, ball)+dot(e, r) < target:
                continue
            weights = [(abs(a)+b)*s for a, b, s in zip(p, e, r)]
        i = max(range(4), key=weights.__getitem__)
        r[i] /= 2
        if r[i] < 1e-12:
            raise ArithmeticError('unable to certify at subdivision limit')
        for sign in (-1, 1):
            child = mid.copy()
            child[i] += sign*r[i]
            stack.append((child, r.copy()))
    return boxes


if __name__ == '__main__':
    rows = ew.read_rows()
    models = [coefficients(rows, k) for k in ('SM', 'dV')]
    exact = '--exact' in sys.argv
    print('Exact rational subdivisions' if exact else 'Floating-point replay')
    for m in models:
        print(m)
    for z in [(0, 0, 0, 0), (-.38358, -.92340, .0138, -1),
              (.95554535, -.29469730, .00930424, -1)]:
        print(z, gain(models, z))
    print('upper 0.04870, boxes', certify(models, '0.04870', exact))
    print('lower -37.3941, boxes', certify(models[::-1], '37.3941', exact))
    print('|pole correlation| <= 0.1, lower -0.330, boxes',
          certify(models[::-1], '.330', exact, '.1'))
