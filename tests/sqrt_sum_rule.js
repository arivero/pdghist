// Run with node tests/sqrt_sum_rule.js from any directory.
"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const docs = path.join(__dirname, "..", "docs");
const data = JSON.parse(fs.readFileSync(path.join(docs, "data.json"), "utf8"));
const byId = {};
const document = { getElementById: id => (byId[id] = byId[id] || { textContent: "" }) };
const ctx = vm.createContext({ fetch: () => new Promise(() => {}), data, document });
vm.runInContext(fs.readFileSync(path.join(docs, "predictions.js"), "utf8"), ctx);
function evaluate(expr) { return vm.runInContext(expr, ctx); }
function near(a, b, tol) { assert.ok(Math.abs(a-b) < tol, `${a} vs ${b}`); }

// Eq. (10) of the paper: sqrt(m_b) = 3 sqrt(m_s) + sqrt(m_c), masses in GeV.
const series = evaluate("sqrtSumRuleSeries(data.quantities)");
const at = year => series.find(row => row.year === year);
const masses = key =>
  evaluate(`bestMassPerYear(data.quantities.find(q => q.key === "${key}"))`);
const s = masses("s_quark_mass"), c = masses("c_quark_mass"), b = masses("b_quark_mass");
const rule = (ms, mc) => (3*Math.sqrt(ms) + Math.sqrt(mc))**2;
assert.ok(series.length > 0);
for (const row of series) {
  near(row.predicted, rule(s[row.year].v, c[row.year].v), 1e-12);
  assert.equal(row.listed, b[row.year].v);
}

// The inputs of the paper are the 2024 and 2025 listings. They give its 4184.5 MeV.
for (const year of [2024, 2025]) {
  near(s[year].v, 0.0935, 1e-12);
  near(c[year].v, 1.2730, 1e-12);
  near(at(year).predicted, 4.1845, 5e-5);
}

// The 2026 listings move the prediction. Its error comes from m_s and m_c.
const p = at(2026);
near(p.predicted, 4.1725, 1e-4);
near(p.listed, 4.186, 1e-12);
const half = (ds, dc) => (rule(s[2026].v + ds, c[2026].v + dc)
  - rule(s[2026].v - ds, c[2026].v - dc))/2;
near(p.sigma, Math.hypot(half(s[2026].e, 0), half(0, c[2026].e)), 1e-6);

// With sqrt(3) in place of 3 the rule would give about 2.75 GeV.
near((Math.sqrt(3)*Math.sqrt(0.0935) + Math.sqrt(1.2730))**2, 2.75, 0.01);

// The page and the reference line on the b-quark card print the rule of the paper.
const html = fs.readFileSync(path.join(docs, "predictions.html"), "utf8");
const app = fs.readFileSync(path.join(docs, "app.js"), "utf8");
assert.ok(html.includes("√m_b = 3·√m_s + √m_c"));
assert.ok(html.includes('id="sqrt-sum-rule"'));
assert.ok(!html.includes("√3·√m_s") && !app.includes("√3·√ms"));
const line = app.match(/b_quark_mass:\s*\[\s*\{\s*value:\s*([0-9.]+),\s*label:\s*"([^"]*)"/);
assert.ok(line, "reference line of the b-quark card");
near(Number(line[1]), at(2025).predicted, 5e-5);
assert.ok(line[2].includes("3·√ms + √mc"));

// The sentence that the page shows for the latest edition.
evaluate("renderSqrtSumRule(data.quantities)");
const text = byId["sqrt-sum-rule"].textContent;
const last = series[series.length - 1];
assert.ok(text.includes(`With the ${last.year} listings`));
assert.ok(text.includes(`${(last.predicted*1000).toFixed(0)} ± ${(last.sigma*1000).toFixed(0)} MeV`));
console.log(text);
