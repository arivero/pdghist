"use strict";

// Render only on the predictions page. The historical tuple series retain
// their original source selection and error bars.
function renderKoideChain(data) {
  const {listed, qcd, ratios, sm} = KoideChain.history(data);
  const byId = id => document.getElementById("chain-" + id);
  const source = new Map(data.quark_mass_conventions.map(c => [c.edition, c.source]));
  const columns = ["sum", "minus", "dm", "plus", "dp", "star", "top", "dt"];
  const scale = key => ["star", "top", "dt"].includes(key) ? 1000 : 1;
  const fixed = (x, places = 3) => x.toFixed(places).replace(/^-/, "−");
  const methods = {
    sigma: "Bars show nominal 1σ errors for independent inputs. Asymmetric errors follow the sign of each derivative.",
    ninety: "Bars show marginal 90% Gaussian intervals from independent inputs, using the larger side for asymmetric errors.",
    envelope: "Tables give the attainable σ range for unknown correlations using larger-side errors. Bars use the upper end.",
    box: "Brackets span the printed input endpoints. The 90% mass intervals and ordinary top errors have different coverage. No joint confidence level is implied."
  };

  function display(row, key, mode, unit = scale(key), places = 3) {
    const point = row.results[key];
    if (!point) return null;
    const value = point.v/unit;
    const fmt = x => fixed(x, places);
    const interval = (lo, hi) => "[" + fmt(lo) + ", " + fmt(hi) + "]";
    let low, high, label;
    if (mode === "box" || point.sigma == null) {
      if (!row.box?.[key]) return {value, text: fmt(value), label: "range unavailable"};
      [low, high] = row.box[key].map(x => x/unit);
      label = interval(low, high);
    } else {
      let down = point.down/unit, up = point.up/unit;
      if (mode === "envelope") {
        const [min, max] = point.envelope.map(x => x/unit);
        down = up = max;
        label = "σ " + interval(min, max);
      } else if (mode === "ninety") {
        down = up = KoideChain.Z90*point.sigma/unit;
        label = interval(value-down, value+up);
      } else {
        label = fmt(up) === fmt(down) ? "± " + fmt(up) : "+" + fmt(up) + " / −" + fmt(down);
      }
      low = value-down;
      high = value+up;
    }
    return {value, low, high, text: fmt(value), label};
  }

  function cell(p, extra = "") {
    return p ? '<td class="num">' + p.text + "<small>" + p.label + "</small>" + extra + "</td>" : "<td>—</td>";
  }
  function cells(row, mode) {
    return columns.map(k => cell(display(row, k, mode))).join("");
  }

  function chart(id, rows, keys, mode, unit) {
    const W = 460, H = 208, left = 57, right = W-16, top = 14, bottom = H-34;
    const svg = el("svg", {viewBox: "0 0 " + W + " " + H, role: "img",
      "aria-label": (id === "deltas" ? "Differences from c + s" : "Predicted minus measured top") +
        " in " + unit + " by edition. Values in the table below."});
    byId(id).replaceChildren(svg);
    const points = rows.flatMap(row => keys.map((key, index) => {
      const p = display(row, key, mode);
      return p && p.low != null && {...p, index, year: row.year};
    }).filter(Boolean));
    if (!points.length) return;
    const min = Math.min(0, ...points.map(p => p.low));
    const max = Math.max(0, ...points.map(p => p.high));
    const pad = (max-min)*0.07 || 1;
    const first = rows[0].year, last = rows.at(-1).year;
    const X = y => left + 6 + (y-first)*(right-left-12)/Math.max(1, last-first);
    const Y = v => top + (max+pad-v)*(bottom-top)/(max-min+2*pad);
    for (const v of niceTicks(min-pad, max+pad, 6)) {
      el("line", {x1: left, x2: right, y1: Y(v), y2: Y(v), class: "grid-line"}, svg);
      el("text", {x: left-6, y: Y(v)+3, "text-anchor": "end",
        class: "tick-label"}, svg).textContent = Number(v.toPrecision(4));
    }
    el("line", {x1: left, x2: right, y1: Y(0), y2: Y(0), stroke: "#59636e",
      "stroke-dasharray": "4 3"}, svg);
    el("text", {x: left-6, y: top-3, "text-anchor": "end", class: "axis-title"}, svg).textContent = unit;
    const years = rows.length <= 8 ? rows.map(r => r.year) :
      niceTicks(first, last, 8).filter(Number.isInteger);
    for (const year of years) {
      el("text", {x: X(year), y: bottom+13, "text-anchor": "middle",
        class: "tick-label"}, svg).textContent = year;
    }
    el("text", {x: (left+right)/2, y: H-3, "text-anchor": "middle",
      class: "axis-title"}, svg).textContent = "PDG edition";
    for (const p of points) {
      const color = p.index ? "#bc4c00" : "#0969da";
      const x = X(p.year) + (keys.length > 1 ? (p.index ? 2.5 : -2.5) : 0);
      const group = el("g", {fill: color, stroke: color}, svg);
      el("title", {}, group).textContent = p.year + " · " + p.text + " " + p.label + " " + unit;
      el("line", {x1: x, x2: x, y1: Y(p.low), y2: Y(p.high), "stroke-width": 1.4}, group);
      for (const v of [p.low, p.high])
        el("line", {x1: x-2.5, x2: x+2.5, y1: Y(v), y2: Y(v)}, group);
      if (p.index) el("rect", {x: -2.5, y: -2.5, width: 5, height: 5,
        transform: "translate(" + x + " " + Y(p.value) + ") rotate(45)"}, group);
      else el("circle", {cx: x, cy: Y(p.value), r: 2.8}, group);
    }
  }

  function refresh() {
    const kind = byId("top").value, mode = byId("error").value;
    const rows = listed.map(x => x[kind]);
    const latest = rows.at(-1);
    const r = latest.results;
    const name = {direct: "Direct", pole: "Pole", running: "Running"}[kind];
    const period = rows.slice(-Number(byId("period").value));
    const label = key => r[key] ? fixed(r[key].v/scale(key)) : "—";
    byId("top-label").innerHTML = name + " t<br>GeV";
    byId("summary").textContent = latest.year + " · C₋ = " + label("minus") +
      " MeV and C₊ = " + (r.plus ? label("plus") + " MeV" : "unavailable") +
      " against c + s = " + label("sum") + " MeV. The predicted top is " +
      label("star") + " GeV" + (r.top ? " against " + label("top") + " GeV (" + kind + ")." : ".");
    byId("method").textContent = methods[mode] + " Early ranges always use brackets.";
    byId("rows").innerHTML = rows.slice().reverse().map(row => {
      const link = source.has(row.year) ? '<a href="' + escapeAttr(source.get(row.year)) + '">' +
        row.year + "</a>" : row.year;
      return '<tr><th scope="row">' + link + (row.partial ? " †" : "") + "</th>" +
        cells(row, mode) + "</tr>";
    }).join("");
    chart("deltas", period, ["dm", "dp"], mode, "MeV");
    chart("tops", period, ["dt"], mode, "GeV");
    byId("shared").textContent = r.dp?.sigma && r.dm?.sigma ?
      "With independent inputs in " + latest.year + ", the shared masses give corr(Δ₋, Δ₊) = " +
      fixed(latest.cov("dm","dp") / (r.dm.sigma*r.dp.sigma)) + ". The difference C₋ − C₊ is " +
      label("split") + " ± " + fixed(r.split.sigma) + " MeV (larger-side σ). " +
      "The difference and the top residual test the same relation. With c + s substituted, " +
      "K₋ = " + fixed(r.km.v, 6) + " and K₊ = " + fixed(r.kp.v, 6) + "." : "";
  }

  for (const name of ["top", "error", "period"]) byId(name).addEventListener("change", refresh);
  refresh();
  byId("qcd").innerHTML = [...qcd].reverse().concat(ratios).map(row => {
    const delta = row.results.dm;
    const bounds = delta.envelope ? "<small>σ range " +
      delta.envelope.map(v => fixed(v, 4)).join("–") + "</small>" : "";
    return '<tr><th scope="row">' + (row.year || "Lattice 2018") + "</th><td>" +
      (row.route || "(b/c)/(s/c)") + "</td>" +
      ["sum","minus","dm","star"].map(k => cell(display(row,k,"sigma",1,k === "star" ? 2 : 4),
        k === "dm" ? bounds : "")).join("") + "</tr>";
  }).join("");
  byId("sm").innerHTML = "<tr>" + cells(sm, "sigma") + "</tr>";
}
