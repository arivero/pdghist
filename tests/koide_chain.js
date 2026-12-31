// Run from anywhere with node tests/koide_chain.js.
"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const chain = require("../docs/koide-chain.js");
const data = require("../docs/data.json");
const history = chain.history(data);
const year = n => history.listed.find(x => x.direct.year === n);
const {direct, pole, running} = year(2026);
const r = direct.results;
const root = Math.sqrt;
const near = (a,b,tol=1e-8) => assert.ok(Math.abs(a-b) < tol, a+" vs "+b);
const K = (...q) => q.reduce((s,x) => s+x*x, 0) / q.reduce((s,x) => s+x, 0)**2;

// Freeze the printed inputs, including the 0.00356 GeV rounding of the top.
for (const [k,v] of Object.entries({s:92.9,c:1272.9,b:4186,t:172600}))
  near(direct.inputs[k].v, v);
assert.equal(r.minus.v.toFixed(3), "1365.615");
assert.equal(r.plus.v.toFixed(3), "1352.022");
near(r.sum.v, 1365.8);
near(r.dm.v, -0.1853001969);
near(r.dp.v, -13.7776422894);
near(r.star.v, 173266.210404016);
near(r.dt.v, 666.210404016);
near(r.bottom.v, 4172.27088866);
near(year(2025).direct.results.bottom.v, 4184.50434782);
near(r.km.v, K(-root(92.9),root(1365.8),root(4186)));
near(r.kp.v, K(root(172600),root(4186),root(1365.8)));
assert.equal(pole.results.top.v, 172100);
assert.equal(running.results.top.v, 162500);
near(pole.results.plus.v,1341.85308439);
near(running.results.plus.v,1152.04580982);
assert.ok(running.results.dp.up > running.results.dp.down);
assert.ok(running.results.dt.up < running.results.dt.down);

// No peeking at t or c, and no backfilling missing entries across editions.
const onlySB = chain.calculate({s:direct.inputs.s, b:direct.inputs.b}).results;
assert.deepEqual(onlySB.star, r.star);
assert.deepEqual(onlySB.minus, r.minus);
assert.equal(onlySB.plus, undefined);
assert.equal(onlySB.sum, undefined);
assert.equal(year(1992).direct.results.plus, undefined);
assert.equal(year(1994).direct.results.plus, undefined);
assert.ok(year(1994).direct.results.star);
assert.equal(year(2011).running.results.plus, undefined);
assert.equal(year(2012).running.results.top.v, 160000);
assert.equal(year(2013).pole.results.plus, undefined);
assert.equal(year(2014).pole.results.top.v, 176700);
assert.equal(year(2007).direct.results.top.v, 172500);
assert.equal(year(2008).direct.inputs.b.v, 4200);
near(year(2011).direct.results.plus.v,1356.06612406);
near(year(2011).direct.results.top.sigma, Math.hypot(600,900));
assert.equal(history.listed.length,31);
for (const edition of history.listed) {
  for (const row of Object.values(edition)) {
    const {minus,plus,star,top} = row.results;
    const a = -root(row.inputs.s.v), z = root(row.inputs.b.v), x = root(minus.v);
    near(K(a, x, z),2/3,1e-13);
    near(K(root(star.v),z,x),2/3,1e-13);
    assert.ok(x < 2*(a+z)); // smaller root
    assert.deepEqual(star, edition.direct.results.star);
    if (plus) {
      near(K(root(top.v),z,root(plus.v)),2/3,1e-13);
      assert.ok(root(plus.v) < 2*(root(top.v)+z));
    }
    for (const [k,[lo,hi]] of Object.entries(row.box))
      assert.ok(lo <= row.results[k].v && row.results[k].v <= hi);
  }
}
assert.equal(chain.smallCharge(chain.constant(-1),chain.constant(2)), null);
assert.equal(chain.smallCharge(chain.constant(1),chain.constant(1)), null);
assert.deepEqual(history.listed.filter(x => x.direct.partial).map(x => x.direct.year),[1994,1996,1997]);
assert.equal(year(1996).direct.results.dm.sigma, undefined);
near(year(1996).direct.box.minus[1], 300 * (2*(1+root(3)))**2);
near(direct.box.star[0],172708.47543309);
near(direct.box.star[1],173824.10842328);

// Shared errors. Check the analytic Jacobian by independent central differences.
const z = 1.6448536269514722;
for (const [key,width] of Object.entries({s:0.7,c:4.5,b:6})) {
  assert.equal(direct.inputs[key].cl,90);
  near(direct.inputs[key].up,width/z);
}
near(direct.inputs.t.up,270);
near(r.dm.sigma,5.12411407166);
near(r.dp.sigma,6.43863117390);
near(r.star.sigma,255.70486655);
near(r.dt.sigma,371.86688314);
near(r.dt.v-z*r.dt.sigma,54.54381,1e-5);
near(direct.cov("dm","dp"),5.10442598426);
near(r.dm.sigma**2,r.minus.sigma**2+r.sum.sigma**2-2*direct.cov("minus","sum"));
near(r.split.sigma**2,r.dm.sigma**2+r.dp.sigma**2-2*direct.cov("dm","dp"));
near(direct.cov("minus","plus"),-0.540400257495);
near(r.dm.envelope[0],1.30067092613);
near(r.dm.envelope[1],7.34565172801);
for (const [key,input] of Object.entries(direct.inputs)) {
  const step = 1e-5*input.v;
  const shifted = sign => chain.calculate({...direct.inputs,
    [key]:{...input,v:input.v+sign*step}}).results;
  const high = shifted(1), low = shifted(-1);
  for (const [name,expr] of Object.entries(direct.expr)) {
    const slope = (high[name].v-low[name].v)/(2*step);
    near(expr.d[key] ?? 0,slope,1e-7*Math.max(1,Math.abs(slope)));
  }
}

// No mixing scales. Early b/s uses the same uncertain c/s as the target.
const first = history.qcd[0], last = history.qcd.at(-1);
assert.equal(first.year,2016);
near(first.masses.b.v,4.53*11.72);
near(first.results.dm.sigma,0.15739853881);
assert.equal(last.year,2026);
near(last.results.sum.sigma,0.047/z);
near(last.masses.b.v,53.88);
near(last.results.dm.v,2.69135084318);
assert.equal(last.results.plus,undefined);
assert.equal(last.results.dt,undefined);
near(history.ratios.results.dm.sigma,0.020014109726);
near(history.sm.results.dp.v,1469.59384011);
near(history.sm.results.dp.sigma,38.43738818);
near(history.sm.results.dt.sigma,2763.25253403);

// Exercise the actual page controls and verify the original K curves still
// use their historical source (including the 2008 mass_width b entry).
const nodes = {};
const node = () => ({children: [], appendChild(c) {this.children.push(c);},
  replaceChildren(...cs) {this.children=cs;}, setAttribute() {}, addEventListener(_,fn){this.change=fn;}});
const document = {getElementById: id => nodes[id] ??= node(), createElementNS: node};
const ctx = vm.createContext({document, data, fetch: () => new Promise(()=>{})});
for (const script of ["koide-chain.js","koide-view.js","predictions.js"])
  vm.runInContext(fs.readFileSync(path.join(__dirname,"../docs",script),"utf8"),ctx);
const original = vm.runInContext('tupleSeries(TUPLES.find(t=>t.name==="(−s, c, b)"),data.quantities)',ctx);
near(original.find(p => p.year===2008).K,K(-root(104),root(1270),root(4680)));
near(original.find(p => p.year===2026).K,K(-root(92.9),root(1273),root(4186)));
const control = id => document.getElementById("chain-"+id);
control("top").value="direct";
control("error").value="sigma";
control("period").value="8";
vm.runInContext("renderKoideChain(data)",ctx);
assert.match(control("summary").textContent,/1365\.615.*1352\.022/);
assert.match(control("sm").innerHTML,/2142\.754/);
assert.match(control("qcd").innerHTML,/2\.6914/);
assert.equal(control("rows").innerHTML.match(/<tr>/g).length,31);
for (const [kind,count] of Object.entries({direct:29,pole:13,running:15})) {
  control("top").value=kind;
  control("period").value="0";
  for (const mode of ["sigma","ninety","envelope","box"]) {
    control("error").value=mode;
    control("error").change();
    assert.doesNotMatch(control("rows").innerHTML,/NaN|undefined|Infinity|range unavailable/);
    const marks = control("tops").children[0].children.filter(x => x.children.length);
    assert.equal(marks.length,count);
  }
}
console.log("Signed Koide predictions and printed 2026 inputs passed");
