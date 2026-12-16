// Run with node tests/down_quark_predictions.js from any directory.
"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const docs = path.join(__dirname, "..", "docs");
const data = JSON.parse(fs.readFileSync(path.join(docs, "data.json"), "utf8"));
const ctx = vm.createContext({ fetch: () => new Promise(() => {}), data });
vm.runInContext(fs.readFileSync(path.join(docs, "predictions.js"), "utf8"), ctx);
function evaluate(expr) { return vm.runInContext(expr, ctx); }
function near(a, b, tol) { assert.ok(Math.abs(a-b) < tol, `${a} vs ${b}`); }

const series = evaluate("downQuarkSeries(data.quantities)");
const p = series.find(row => row.year === 2026);
assert.ok(p);
const listed = evaluate("tupleSeries(TUPLES.find(t => t.name.includes('listing values')), data.quantities)");
near(listed.find(row => row.year === 2026).K, 0.66410, 0.00001);
near(p.ratio, 92.9/4.70, 1e-10);
const listedBS = data.quantities.find(q => q.key === "b_over_s").series.pdg_database;
const bs2026 = listedBS.find(row => row.year === 2026).value;
const inv = (light, heavy) => (light + 1 + 1/heavy)/(Math.sqrt(light) + 1 + 1/Math.sqrt(heavy))**2;
near(p.K, inv(p.ratio, bs2026), 1e-12);
near(inv(p.ratio, 53.94), 0.66704, 0.00001);
const dx = 0.00001;
const lightSlope = (inv(p.ratio*Math.exp(dx), bs2026) - inv(p.ratio*Math.exp(-dx), bs2026))/(2*dx);
const heavySlope = (inv(p.ratio, bs2026*Math.exp(dx)) - inv(p.ratio, bs2026*Math.exp(-dx)))/(2*dx);
near(p.sigma, Math.abs(lightSlope)*(.07/4.70+.7/92.9)
  + Math.abs(heavySlope)*listedBS.find(row => row.year===2026).error_positive/bs2026, 1e-10);
assert.ok(series.every(row => listedBS.some(r => r.year === row.year)));
assert.equal(evaluate("downQuarkSeries(data.quantities.filter(q => q.key !== 'b_over_s')).length"), 0);
const sd = data.quantities.find(q => q.key === "s_over_d").series.pdg_database.find(r => r.year === 2026);
assert.equal(sd.limit_type, "R");
assert.equal(sd.value_text, "17 -- 22");
console.log(`2026 common-scale K = ${p.K.toFixed(7)}, upper sigma = ${p.sigma.toFixed(7)}`);

// Convention epochs of the listing-value inputs (data/quark_mass_conventions.yaml).
const epochs = evaluate("conventionEpochs(data.quark_mass_conventions)");
assert.deepEqual(JSON.parse(JSON.stringify(epochs.map(e => [e.from, e.to]))),
  [[1992, 1992], [1994, 1997], [1998, 2003], [2004, 2018], [2019, 2021], [2022, 2026]]);
const at = y => epochs.find(e => e.editions.includes(y));
assert.equal(at(1996).light.scale, "about 1 GeV");
assert.equal(at(1998).light.scale, "about 2 GeV");
assert.equal(at(2026).light.scale, "2 GeV");
assert.equal(at(1992).bottom, "potential-model mass");
assert.equal(at(2026).bottom, "MS-bar mass at mu = m_b");
const listedYears = listed.map(row => row.year);
assert.ok(listedYears.every(y => at(y)), "every listing-value edition has a convention");
console.log(`${epochs.length} convention epochs over ${listedYears.length} listing-value editions`);
