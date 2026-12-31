"use strict";

// Signed Koide completions. Masses are in MeV, or in units of s for QCD ratios.
// Each expression carries its gradient with respect to the *original* inputs.
const KoideChain = (() => {
  const Z90 = 1.6448536269514722;
  const constant = v => ({v, d: {}});
  const variable = (key, v) => ({v, d: {[key]: 1}});
  function derived(v, ...terms) {
    const d = {};
    for (const [factor, x] of terms) {
      for (const [key, slope] of Object.entries(x.d))
        d[key] = (d[key] ?? 0) + factor * slope;
    }
    return {v, d};
  }
  const add = (x, y) => derived(x.v + y.v, [1, x], [1, y]);
  const sub = (x, y) => derived(x.v - y.v, [1, x], [-1, y]);
  const mul = (x, y) => derived(x.v * y.v, [y.v, x], [x.v, y]);
  const div = (x, y) => derived(x.v / y.v, [1/y.v, x], [-x.v/y.v**2, y]);
  const square = x => mul(x, x);
  function root(m, sign = 1) {
    if (!(m.v > 0)) throw new RangeError("Expected a positive mass");
    const q = sign * Math.sqrt(m.v);
    return derived(q, [0.5/q, m]);
  }

  function K(...charges) {
    const sum = charges.reduce(add);
    if (!sum.v) throw new RangeError("Zero signed charge sum");
    return div(charges.map(square).reduce(add), square(sum));
  }

  // x² − 4(a+b)x + a² + b² − 4ab = 0. Check the sign BEFORE squaring.
  function smallCharge(a, b) {
    const disc = 3 * (a.v**2 + 4*a.v*b.v + b.v**2);
    if (!(disc > 0)) return null;  // no regular branch at the fold
    const r = Math.sqrt(disc);
    const x = 2*(a.v + b.v) - r;
    if (!(x > 0)) return null;
    return derived(x, [2 - 3*(a.v + 2*b.v)/r, a], [2 - 3*(b.v + 2*a.v)/r, b]);
  }

  // The other root for (√b, √C−) follows by Viète. Neither c nor t enters.
  function predict(s, b) {
    const a = root(s, -1), z = root(b);
    const x = smallCharge(a, z);
    if (!x) return {};
    return {minus: square(x), star: square(sub(mul(constant(4), add(z, x)), a))};
  }

  function evaluate({s, c, b, t}) {
    const out = s && b ? predict(s, b) : {};
    if (t) out.top = t;
    if (out.star && t) out.dt = sub(out.star, t);
    if (b && t) {
      const x = smallCharge(root(t), root(b));
      if (x) out.plus = square(x);
    }
    if (s && c) {
      out.sum = add(c, s);
      out.bottom = square(add(mul(constant(3), root(s)), root(c)));
      if (b) out.db = sub(out.bottom, b);
      if (out.minus) out.dm = sub(out.minus, out.sum);
      if (out.plus) out.dp = sub(out.plus, out.sum);
      if (b) out.km = K(root(s, -1), root(out.sum), root(b));
      if (b && t) out.kp = K(root(t), root(b), root(out.sum));
    }
    if (out.minus && out.plus) out.split = sub(out.minus, out.plus);
    return out;
  }

  // PDG display precision is part of this test. Never fall back to a
  // mass_width entry, an unrounded fit, or a one-sided bound.
  function printed(row) {
    if (!row || !row.value_text || ["L", "U"].includes(row.limit_type)) return null;
    const text = row.value_text.trim().replace(/\s*\(.*\)$/, "").replace(/\s/g, "");
    if (/^[<>]/.test(text)) return null;
    const f = {GeV: 1000, MeV: 1, "": 1}[row.unit];
    if (!f) throw new RangeError("Unexpected unit " + row.unit);
    const range = text.match(/^([\d.]+)(?:to|--)([\d.]+)$/);
    if (range) {
      const bounds = range.slice(1).map(x => f*Number(x));
      return {v: (bounds[0]+bounds[1])/2, bounds, range: true};
    }
    // Some Q007TP editions print separate statistical and systematic errors.
    const symmetric = text.match(/^([\d.]+)((?:\+-[\d.]+)+)$/);
    const asymmetric = text.match(/^([\d.]+)\+([\d.]+)-([\d.]+)$/);
    if (!symmetric && !asymmetric) throw new Error("Unrecognized PDG value " + text);
    const v = f * Number((symmetric || asymmetric)[1]);
    const up = symmetric ? f*Math.hypot(...symmetric[2].split("+-").slice(1).map(Number))
      : f*Number(asymmetric[2]);
    const down = symmetric ? up : f*Number(asymmetric[3]);
    const cl = row.confidence_level;
    if (cl != null && cl !== 90) throw new Error("Check interval level " + cl);
    const z = cl === 90 ? Z90 : 1;
    return {v, down: down/z, up: up/z, bounds: [v-down, v+up], cl};
  }

  // Covariance J Σ Jᵀ. A symmetric larger-side proxy is used for covariance
  // and its sharp bounds. Side-specific errors below retain asymmetry.
  function covariance(a, b, inputs, R) {
    if (inputs.some(x => x.range && (a.d[x.key] || b.d[x.key]))) return null;
    let cov = 0;
    for (const [i, x] of inputs.entries()) {
      if (!a.d[x.key]) continue;
      for (const [j, y] of inputs.entries()) {
        if (!b.d[y.key]) continue;
        const rho = R ? R[i][j] : Number(i === j);
        cov += a.d[x.key]*b.d[y.key]*x.sigma*y.sigma*rho;
      }
    }
    return cov;
  }

  function propagate(inputs, expressions, R) {
    const out = {};
    for (const [key, expr] of Object.entries(expressions)) {
      const used = inputs.filter(x => expr.d[x.key]);
      if (used.some(x => x.range)) {
        out[key] = {v: expr.v};
        continue;
      }
      const sigma = Math.sqrt(covariance(expr, expr, inputs, R));
      const bars = used.map(x => Math.abs(expr.d[x.key])*x.sigma);
      const hi = bars.reduce((a,b) => a+b, 0);
      const lo = Math.max(0, 2*Math.max(0, ...bars) - hi);
      const side = positive => Math.hypot(...used.map(x => expr.d[x.key] *
        ((expr.d[x.key] > 0) === positive ? x.up : x.down)));
      out[key] = {v: expr.v, sigma, down: R ? sigma : side(false), up: R ? sigma : side(true),
        envelope: R ? null : [lo, hi]};
    }
    return out;
  }

  // Exact image of the printed input box for the historical mass hierarchy.
  // C−, C−−s and t* rise with s. At fixed s their b extrema can also
  // occur at a stationary point or the discriminant boundary (see note).
  function massBounds({s, c, b, t}) {
    const box = {};
    function include(key, value) {
      const [lo, hi] = box[key] || [Infinity, -Infinity];
      box[key] = [Math.min(lo, value), Math.max(hi, value)];
    }
    const edge = (2 + Math.sqrt(3))**2;
    const inside = (x, interval) => x >= interval[0] && x <= interval[1];
    const tops = t ? t.bounds : [];
    if (t) box.top = tops;
    for (const S of s.bounds) for (const C of c.bounds) {
      include("sum", S+C);
      const bottom = (3*Math.sqrt(S)+Math.sqrt(C))**2;
      include("bottom", bottom);
      for (const B of b.bounds) {
        include("db", bottom-B);
        for (const T of tops) {
          const x = smallCharge(root(constant(T)), root(constant(B)));
          if (x) {
            include("plus", x.v**2);
            include("dp", x.v**2-S-C);
          }
        }
      }
    }
    for (const S of [...s.bounds, ...b.bounds.map(B => B/edge)]) {
      if (!inside(S, s.bounds)) continue;
      const candidates = [...b.bounds, S*edge, S*(2+2*Math.sqrt(3))**2,
        S*(2+3/Math.sqrt(2))**2];
      for (const B of candidates) {
        if (!inside(B, b.bounds) || B < S*edge - 1e-9) continue;
        const r = Math.abs(B-S*edge) < 1e-9 ? 0 : Math.sqrt(3*(S+B-4*Math.sqrt(S*B)));
        const x = 2*(Math.sqrt(B)-Math.sqrt(S)) - r;
        const star = (Math.sqrt(S)+4*(Math.sqrt(B)+x))**2;
        include("minus", x*x);
        include("star", star);
        for (const C of c.bounds) include("dm", x*x-S-C);
        for (const T of tops) include("dt", star-T);
      }
    }
    return {box, partial: b.bounds[0] < edge*s.bounds[1]};
  }

  function calculate(values, transform = x => x, R = null) {
    const inputs = Object.entries(values).filter(([, x]) => x).map(([key, x]) =>
      ({key, ...x, sigma: x.range ? null : x.sigma ?? Math.max(x.down, x.up)}));
    const variables = Object.fromEntries(inputs.map(x => [x.key, variable(x.key, x.v)]));
    const masses = transform(variables);
    const expr = evaluate(masses);
    const results = propagate(inputs, expr, R);
    const cov = (a, b) => covariance(expr[a], expr[b], inputs, R);
    return {results, expr, cov, masses};
  }

  function history(data) {
    function series(key) {
      const rows = data.quantities.find(q => q.key === key)?.series.pdg_database || [];
      return new Map(rows.map(p => [p.year, printed(p)]));
    }
    function extra(key, year) {
      const column = data.koide_supplement[key];
      const row = column?.editions[year];
      return row ? printed({...row, unit: column.unit}) : null;
    }
    const [S, C, B, T] = ["s", "c", "b", "t"].map(k => series(k+"_quark_mass"));
    const BS = series("b_over_s");
    const listed = [], qcd = [];
    const years = [...new Set([...S.keys(), ...B.keys(), ...BS.keys(),
      ...Object.keys(data.koide_supplement.b_over_c.editions).map(Number)])].sort((a,b) => a-b);
    for (const year of years) {
      const s = S.get(year), c = C.get(year), b = B.get(year);
      if (b && (s || T.get(year))) {
        const tops = {direct: T.get(year), pole: extra("pole", year), running: extra("running", year)};
        const comparisons = {};
        for (const [kind, t] of Object.entries(tops)) {
          const inputs = {s, c, b, t};
          const row = calculate(inputs);
          if (s && c) Object.assign(row, massBounds(inputs));
          comparisons[kind] = {...row, inputs, year};
        }
        listed.push(comparisons);
      }
      const cs = extra("c_over_s", year), bs = BS.get(year), bc = extra("b_over_c", year);
      if (!cs || !(bs || bc)) continue;
      const row = calculate(bs ? {cs, bs} : {cs, bc}, x => ({
        s: constant(1), c: x.cs, b: x.bs || mul(x.cs, x.bc)
      }));
      qcd.push({...row, year, route: bs ? "b/s" : "(b/c)(c/s)"});
    }
    const {lattice, sm} = data.koide_benchmarks;
    const fixed = (table, transform) => calculate(Object.fromEntries(
      table.inputs.map(x => [x.key, {v: x.value, sigma: x.sigma}])), transform, table.correlation);
    const ratios = fixed(lattice, x => ({
      s: constant(1), c: div(constant(1), x.sc), b: div(x.bc, x.sc)
    }));
    return {listed, qcd, ratios, sm: fixed(sm)};
  }

  return {Z90, K, constant, root, smallCharge, predict, printed, calculate, massBounds, history};
})();

if (typeof module !== "undefined") module.exports = KoideChain;
