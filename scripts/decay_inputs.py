#!/usr/bin/env python3
"""Freeze baryon, meson and lepton inputs and baryon-number-violating limits
by PDG edition (issue #5).

Input : data/_sqlite/pdgall-2026.0.sqlite and data/_sqlite/pdgall-2025-v0.2.2.sqlite
        (each edition read from its own release of the PDG database)
        data/decay_inputs/updates.yaml (hand-entered results published after
        an edition, kept as a separate version)
Output: data/decay_inputs/<edition>.yaml
        data/decay_inputs/diff_2025_2026.yaml

Every number carries its PDG Identifier, the value type of the selected row
and the database release.  Widths are derived with one convention:
Gamma = hbar / tau, hbar = 6.582119569e-25 GeV s (exact in the 2019 SI),
1 yr = 365.25 d = 3.15576e7 s (Julian year).

Run `python3 scripts/decay_inputs.py --check` to recompute the derived
columns of the committed YAML without the database.
"""
import argparse
import os
import re
import sqlite3
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extract_db import parse_value_text  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(DATA, "decay_inputs")

HBAR_GEV_S = 6.582119569e-25
YEAR_S = 365.25 * 86400.0
DATABASES = {2026: "pdgall-2026.0.sqlite", 2025: "pdgall-2025-v0.2.2.sqlite"}

# Same preference as scripts/extract_db.py.
VALUE_TYPE_RANK = {"V": 0, "FC": 1, "AC": 2, "DR": 3, "E": 4, "L": 5}

# key, PDG particle id, kind, content, electric charge of the listed state,
# mass id, lifetime id.  All masses are physical masses of the listed charge
# state.  Isospin-averaged pure-QCD lattice masses are a different observable
# and are deliberately not stored here.
PARTICLES = [
    ("p", "S016", "baryon", "uud", 1, "S016M", "S016T"),
    ("n", "S017", "baryon", "udd", 0, "S017M", "S017T"),
    ("Lambda", "S018", "baryon", "uds, I=0", 0, "S018M", "S018T"),
    ("Sigma0", "S021", "baryon", "uds, I=1", 0, "S021M", "S021T"),
    ("pi_plus", "S008", "meson", "u dbar (pi+)", 1, "S008M", "S008T"),
    ("pi0", "S009", "meson", "(u ubar - d dbar)/sqrt2", 0, "S009M", "S009T"),
    ("K_plus", "S010", "meson", "u sbar (K+)", 1, "S010M", "S010T"),
    ("B_plus", "S041", "meson", "u bbar (B+), a charged bottom meson", 1,
     "S041M", "S041T"),
    ("e", "S003", "lepton", "e-", -1, "S003M", None),
    ("mu", "S004", "lepton", "mu-", -1, "S004M", "S004T"),
    ("tau", "S035", "lepton", "tau-", -1, "S035M", "S035T"),
]

# Charge, baryon number, lepton number.  "nu?" is an invisible neutral
# lepton whose lepton number (nu or nubar) the experiment does not resolve.
STATES = {
    "p": (1, 1, 0), "n": (0, 1, 0), "Lambda": (0, 1, 0),
    "e+": (1, 0, -1), "e-": (-1, 0, 1), "mu+": (1, 0, -1), "mu-": (-1, 0, 1),
    "pi+": (1, 0, 0), "pi-": (-1, 0, 0), "pi0": (0, 0, 0),
    "K+": (1, 0, 0), "K-": (-1, 0, 0), "K0": (0, 0, 0),
    "nu?": (0, 0, None),
}

# Nucleon limits: key, nucleon, final state, PDG summary row, PDG
# partial-lifetime row.  The summary row of an "N --> ..." mode lists the
# neutron and proton limits together; the measurement column PARTICLE says
# which nucleon each measurement concerns.
NUCLEON_LIMITS = [
    ("n_to_e+_pi-", "n", ["e+", "pi-"], "S016.6", "S016T06"),
    ("n_to_mu+_pi-", "n", ["mu+", "pi-"], "S016.7", "S016T07"),
    ("n_to_e+_K-", "n", ["e+", "K-"], "S016.8", "S016T08"),
    ("n_to_mu+_K-", "n", ["mu+", "K-"], "S016.9", "S016T09"),
    ("n_to_pi0_invisible", "n", ["pi0", "nu?"], "S016.10", "S016T10"),
    ("p_to_e+_pi0", "p", ["e+", "pi0"], "S016.6", "S016T06"),
    ("p_to_mu+_pi0", "p", ["mu+", "pi0"], "S016.7", "S016T07"),
    ("p_to_pi+_invisible", "p", ["pi+", "nu?"], "S016.10", "S016T10"),
    # Opposite lepton charge (Delta(B-L) = -2); controls for the
    # orientation of the kaon and pion rows.
    ("n_to_e-_pi+", "n", ["e-", "pi+"], "S016.29", "S016T29"),
    ("n_to_e-_K+", "n", ["e-", "K+"], "S016.33", "S016T40"),
]

# Lambda limits: key, final state, PDG summary row, PDG ratio row.
LAMBDA_LIMITS = [
    ("Lambda_to_pi-_e+", ["pi-", "e+"], "S018.9", "S018R09"),
    ("Lambda_to_pi-_mu+", ["pi-", "mu+"], "S018.10", "S018R10"),
    ("Lambda_to_K-_e+", ["K-", "e+"], "S018.13", "S018R13"),
    ("Lambda_to_K-_mu+", ["K-", "mu+"], "S018.14", "S018R14"),
    ("Lambda_to_pi+_e-", ["pi+", "e-"], "S018.7", "S018R07"),
    ("Lambda_to_K+_e-", ["K+", "e-"], "S018.11", "S018R11"),
]

# Requested modes with no PDG row in the edition; the free-particle total
# width is the only bound.
MISSING = [
    ("Sigma0_to_pi-_e+", "Sigma0",
     "no Sigma0 baryon-number-violating limit in the listings; Sigma0 decays "
     "electromagnetically to Lambda gamma, so its total width is the only "
     "bound"),
    ("Lambda_to_pi0_invisible", "Lambda",
     "no Lambda --> pi0 nu row; the nearest rows are Lambda --> invisible "
     "(S018.103) and Lambda --> K0S nu (S018.15)"),
    ("free_n_to_e+_pi-", "n",
     "all n limits above are for neutrons bound in nuclei; for a free "
     "neutron only the total width from the mean life bounds the mode"),
]


def best_row(con, pdgid, edition):
    rows = con.execute(
        "SELECT * FROM pdgdata WHERE pdgid=? AND edition=?",
        (pdgid, str(edition))).fetchall()
    if not rows:
        return None
    rows.sort(key=lambda r: (-int(r["in_summary_table"]),
                             VALUE_TYPE_RANK.get(r["value_type"], 9)))
    return rows[0]


def row_record(r):
    """Freeze the printed summary value.  The unrounded database number is
    kept beside it for reference."""
    scale = 10.0 ** r["display_power_of_ten"]
    rec = {"pdgid": r["pdgid"], "unit": r["unit_text"],
           "display": r["display_value_text"],
           "display_power_of_ten": r["display_power_of_ten"],
           "value_type": r["value_type"], "value_unrounded": r["value"]}
    if r["limit_type"]:
        rec["value"] = r["value"]
    else:
        v, ep, en = parse_value_text(r["display_value_text"])
        rec.update(value=float(f"{v * scale:.12g}"),
                   error_positive=float(f"{ep * scale:.12g}"),
                   error_negative=float(f"{en * scale:.12g}"))
    if r["limit_type"]:
        rec["limit_type"] = r["limit_type"]
        rec["confidence_level"] = r["confidence_level"]
    if r["comment"]:
        rec["comment"] = r["comment"]
    return rec


def width_from_lifetime(rec):
    """Return (Gamma, sigma_plus, sigma_minus) in GeV, or an upper bound."""
    unit = {"s": 1.0, "years": YEAR_S}[rec["unit"]]
    tau = rec["value"] * unit
    gamma = HBAR_GEV_S / tau
    if rec.get("limit_type") == "L":
        return {"total_width_upper_GeV": gamma}
    # A longer lifetime gives a smaller width: the errors swap sides.
    lo = HBAR_GEV_S / (tau + rec["error_positive"] * unit)
    hi = HBAR_GEV_S / (tau - rec["error_negative"] * unit)
    return {"total_width_GeV": gamma, "total_width_error_plus_GeV": hi - gamma,
            "total_width_error_minus_GeV": gamma - lo}


def ledger(initial, final):
    q = STATES[initial][0] - sum(STATES[f][0] for f in final)
    b = sum(STATES[f][1] for f in final) - STATES[initial][1]
    lep = [STATES[f][2] for f in final]
    dl = None if None in lep else sum(lep) - STATES[initial][2]
    return q, b, dl


def measurements(con, pdgid):
    """Measurement rows of a limit, grouped by measurement id."""
    out = {}
    for r in con.execute(
            "SELECT m.id AS mid, v.column_name, v.value, v.value_text, "
            "v.used_in_average, r.document_id, r.publication_name, "
            "r.publication_year, r.inspire_id, r.title FROM pdgmeasurement m "
            "JOIN pdgmeasurement_values v ON v.pdgmeasurement_id=m.id "
            "JOIN pdgreference r ON r.id=m.pdgreference_id "
            "WHERE m.pdgid=? ORDER BY m.sort, v.sort", (pdgid,)):
        m = out.setdefault(r["mid"], {"reference": " ".join(
            r["document_id"].split()), "journal": r["publication_name"],
            "inspire": r["inspire_id"], "title": r["title"]})
        m[r["column_name"]] = r["value"] if r["value"] is not None \
            else r["value_text"]
        if r["column_name"] in ("LIMIT", "VALUE"):
            m["used"] = bool(r["used_in_average"])
    return list(out.values())


REF_KEYS = ("reference", "journal", "inspire", "title")

# Detector and target of the references that set the selected limits.
# Super-Kamiokande and IMB-3 are water Cherenkov detectors: protons are free
# (hydrogen) or bound in 16O, neutrons are bound in 16O.  An unknown
# reference stops the script so that its target is checked by hand.
TARGETS = {
    "1827343": "Super-Kamiokande, water",
    "1600785": "Super-Kamiokande, water",
    "1234231": "Super-Kamiokande, water",
    "495353": "IMB-3, water",
    "321286": "Frejus, iron",
    "270247": "see reference (multitrack search)",
}


def target(nucleon, inspire):
    where = TARGETS[inspire]
    if nucleon == "n":
        return f"neutrons bound in nuclei ({where}); no free-neutron target"
    if "water" in where:
        return f"protons free in hydrogen and bound in 16O ({where})"
    return f"protons bound in nuclei ({where})"


def summary_limit(display, nucleon):
    """Parse '>5300(n),>24000(p)' or '>65' into the nucleon's number."""
    parts = dict()
    for item in display.replace("&gt;", ">").split(","):
        m = re.match(r"^>\s*([\d.]+)\s*(?:\((\w)\))?$", item.strip())
        if not m:
            raise ValueError(display)
        parts[m.group(2) or "*"] = float(m.group(1))
    return parts.get(nucleon, parts.get("*"))


def nucleon_limit(con, edition, key, nucleon, final, summary_id, tau_id):
    srow = best_row(con, summary_id, edition)
    trow = best_row(con, tau_id, edition)
    assert trow["unit_text"] == "years" and trow["display_power_of_ten"] == 30
    limit_e30 = summary_limit(srow["display_value_text"], nucleon)
    # The measurement that sets the summary limit for this nucleon.
    best = None
    for m in measurements(con, tau_id):
        if m.get("PARTICLE", nucleon) != nucleon or not m.get("used"):
            continue
        if best is None or m["LIMIT"] > best["LIMIT"]:
            best = m
    assert abs(best["LIMIT"] / 1e30 - limit_e30) < 1e-9 * limit_e30, key
    q, db, dl = ledger(nucleon, final)
    assert q == 0, key
    tau_yr = float(f"{limit_e30:.6g}e30")
    rec = {
        "type": "partial_lifetime_lower_limit",
        "initial": nucleon, "final": final,
        "charge_balance": q, "delta_B": db, "delta_L": dl,
        "delta_B_minus_L": None if dl is None else db - dl,
        "invisible_lepton_charge_resolved": "nu?" not in final,
        "target": target(nucleon, best["inspire"]),
        "summary_row": summary_id, "summary_display": srow["display_value_text"],
        "lifetime_row": tau_id, "lifetime_row_description": con.execute(
            "SELECT description FROM pdgid WHERE pdgid=?",
            (tau_id,)).fetchone()[0],
        "partial_lifetime_lower_yr": tau_yr,
        "confidence_level": srow["confidence_level"],
        "reference": {k: best[k] for k in REF_KEYS},
        "partial_width_upper_GeV": HBAR_GEV_S / (tau_yr * YEAR_S),
    }
    if "nu?" in final:
        rec["invisible_note"] = (
            "the PDG row writes nu; the reference title names nubar "
            "(Delta(B-L) = 0); the detector does not observe the neutrino, so "
            "its lepton number is assumed, not measured")
    return key, rec


def lambda_limit(con, edition, key, final, summary_id, ratio_id, width):
    r = best_row(con, ratio_id, edition)
    if r is None:
        return key, {"type": "missing", "summary_row": summary_id,
                     "note": f"no {ratio_id} row in edition {edition}"}
    q, db, dl = ledger("Lambda", final)
    assert q == 0, key
    ms = [m for m in measurements(con, ratio_id) if m.get("used")]
    rec = {
        "type": "branching_fraction_upper_limit",
        "initial": "Lambda", "final": final,
        "charge_balance": q, "delta_B": db, "delta_L": dl,
        "delta_B_minus_L": db - dl,
        "invisible_lepton_charge_resolved": True,
        "target": "free Lambda hyperons (see reference title)",
        "summary_row": summary_id, "ratio_row": ratio_id,
        "ratio_row_description": con.execute(
            "SELECT description FROM pdgid WHERE pdgid=?",
            (ratio_id,)).fetchone()[0],
        "branching_fraction_upper": r["value"],
        "confidence_level": r["confidence_level"],
        "reference": [{k: m[k] for k in REF_KEYS} for m in ms],
        "partial_width_upper_GeV": r["value"] * width,
    }
    return key, rec


def build(edition):
    path = os.path.join(DATA, "_sqlite", DATABASES[edition])
    con = sqlite3.connect(path)
    con.row_factory = sqlite3.Row
    info = dict(con.execute("SELECT name, value FROM pdginfo").fetchall())
    assert info["edition"] == str(edition)
    particles = {}
    for key, pid, kind, content, charge, mid, tid in PARTICLES:
        m = row_record(best_row(con, mid, edition))
        assert m["unit"] == "MeV"
        rec = {"pdg_particle": pid, "kind": kind, "content": content,
               "charge": charge,
               "mass_definition": "physical mass of the listed state "
                                  "(PDG summary table)",
               "mass": m, "mass_GeV": m["value"] / 1000.0,
               "mass_error_GeV": max(m["error_positive"],
                                     m["error_negative"]) / 1000.0}
        if tid:
            t = row_record(best_row(con, tid, edition))
            rec["mean_life"] = t
            rec.update(width_from_lifetime(t))
        else:
            rec["mean_life"] = "stable; no mean-life row under this particle"
        particles[key] = rec
    widths = {"Lambda": particles["Lambda"]["total_width_GeV"]}
    limits = dict(nucleon_limit(con, edition, *row)
                  for row in NUCLEON_LIMITS)
    limits.update(lambda_limit(con, edition, *row, widths["Lambda"])
                  for row in LAMBDA_LIMITS)
    for key, parent, note in MISSING:
        p = particles[parent]
        limits[key] = {"type": "total_width_budget", "initial": parent,
                       "note": note,
                       "partial_width_upper_GeV": p["total_width_GeV"]}
    con.close()
    return {
        "edition": edition,
        "source": {"file": DATABASES[edition],
                   "data_release": info["data_release_timestamp"],
                   "citation": info["citation"],
                   "api": "https://pdgapi.lbl.gov/"},
        "conventions": {"hbar_GeV_s": HBAR_GEV_S, "year_s": YEAR_S,
                        "width": "Gamma = hbar/tau; a partial-lifetime limit "
                                 "tau/B > T gives Gamma_i < hbar/T; a "
                                 "branching-fraction limit B < b gives "
                                 "Gamma_i < b hbar/tau_parent at the central "
                                 "tau_parent"},
        "particles": particles,
        "limits": limits,
    }


def flat(doc):
    out = {}
    for k, p in doc["particles"].items():
        out[f"{k}.mass"] = p["mass"]["display"]
        t = p["mean_life"]
        if isinstance(t, dict):
            power = t["display_power_of_ten"]
            out[f"{k}.mean_life"] = t["display"] + (
                f" x 10^{power}" if power else "") + f" {t['unit']}"
    for k, lim in doc["limits"].items():
        if lim["type"] == "partial_lifetime_lower_limit":
            out[f"{k}.limit"] = (f"> {lim['partial_lifetime_lower_yr']:.3g} yr "
                                 f"({lim['reference']['reference']})")
        elif lim["type"] == "branching_fraction_upper_limit":
            out[f"{k}.limit"] = (f"B < {lim['branching_fraction_upper']:.3g} (" +
                                 ", ".join(r["reference"] for r in lim["reference"]) + ")")
    return out


def diff(old, new):
    a, b = flat(old), flat(new)
    rows = []
    for k in sorted(set(a) | set(b)):
        if a.get(k) != b.get(k):
            rows.append({"quantity": k, str(old["edition"]): a.get(k),
                         str(new["edition"]): b.get(k)})
    return rows


def check(doc):
    """Recompute every derived width in a committed edition file."""
    conv = doc["conventions"]
    for k, p in doc["particles"].items():
        t = p["mean_life"]
        if not isinstance(t, dict):
            continue
        tau = t["value"] * {"s": 1.0, "years": conv["year_s"]}[t["unit"]]
        key = "total_width_upper_GeV" if t.get("limit_type") == "L" \
            else "total_width_GeV"
        assert abs(p[key] * tau / conv["hbar_GeV_s"] - 1) < 1e-12, k
    for k, lim in doc["limits"].items():
        if lim["type"] == "partial_lifetime_lower_limit":
            g = conv["hbar_GeV_s"] / (lim["partial_lifetime_lower_yr"]
                                      * conv["year_s"])
        elif lim["type"] == "branching_fraction_upper_limit":
            g = lim["branching_fraction_upper"] * \
                doc["particles"]["Lambda"]["total_width_GeV"]
        elif lim["type"] == "total_width_budget":
            g = doc["particles"][lim["initial"]]["total_width_GeV"]
        else:
            continue
        assert abs(lim["partial_width_upper_GeV"] / g - 1) < 1e-12, k
        if "final" in lim:
            assert ledger(lim["initial"], lim["final"])[0] == 0, k
    return True


def dump(obj, path):
    with open(path, "w") as fh:
        yaml.safe_dump(obj, fh, sort_keys=False, allow_unicode=True, width=100)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("--check", action="store_true",
                    help="verify the committed YAML without the database")
    args = ap.parse_args()
    if args.check:
        for ed in DATABASES:
            with open(os.path.join(OUT, f"{ed}.yaml")) as fh:
                check(yaml.safe_load(fh))
        print("derived widths and charge balance reproduced")
        return
    os.makedirs(OUT, exist_ok=True)
    docs = {ed: build(ed) for ed in DATABASES}
    for ed, doc in docs.items():
        check(doc)
        dump(doc, os.path.join(OUT, f"{ed}.yaml"))
    rows = diff(docs[2025], docs[2026])
    dump({"from": 2025, "to": 2026,
          "note": "display strings and limits that differ between the two "
                  "editions; identical entries are omitted",
          "compared": len(flat(docs[2026])),
          "changes": rows}, os.path.join(OUT, "diff_2025_2026.yaml"))
    for r in rows:
        print(r)


if __name__ == "__main__":
    sys.exit(main())
