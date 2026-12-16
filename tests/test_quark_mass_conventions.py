"""The scale/scheme record covers every edition of the listing-value series."""
import json
import os

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONV = os.path.join(ROOT, "data", "quark_mass_conventions.yaml")
KEYS = ("d_quark_mass", "s_quark_mass", "b_quark_mass")


def load():
    with open(CONV) as fh:
        return yaml.safe_load(fh)["editions"]


def listing_editions():
    years = []
    for name in os.listdir(os.path.join(ROOT, "data")):
        path = os.path.join(ROOT, "data", name, "summary.yaml")
        if not (name.isdigit() and os.path.exists(path)):
            continue
        with open(path) as fh:
            q = (yaml.safe_load(fh) or {}).get("quantities", {})
        if all(k in q for k in KEYS):
            years.append(int(name))
    return sorted(years)


def test_every_listing_edition_has_a_sourced_convention():
    conv = {c["edition"]: c for c in load()}
    years = listing_editions()
    assert years and years[0] == 1992 and years[-1] == 2026
    for y in years:
        c = conv[y]
        assert c["source"].startswith("https://pdg.lbl.gov/")
        assert c["locator"] and c["quote_light"] and c["quote_bottom"]
        assert c["tables_edition"] <= y


def test_light_scale_steps_and_bottom_definition():
    conv = {c["edition"]: c for c in load()}
    assert conv[1992]["light"]["scale"] == "not stated"
    assert all(conv[y]["light"]["scale"] == "about 1 GeV" for y in (1994, 1996, 1997))
    assert all(conv[y]["light"]["scale"] == "about 2 GeV" for y in (1998, 2010, 2021))
    assert conv[2022]["light"]["scale"] == "2 GeV"
    assert conv[1992]["bottom"] == "potential-model mass"
    assert conv[2003]["bottom"] == conv[2002]["bottom"]
    assert conv[2026]["bottom"] == "MS-bar mass at mu = m_b"


def test_editions_that_reuse_tables_copy_their_convention():
    conv = {c["edition"]: c for c in load()}
    for c in conv.values():
        if c["tables_edition"] != c["edition"]:
            src = conv[c["tables_edition"]]
            assert (c["light"], c["bottom"]) == (src["light"], src["bottom"])


def test_site_data_carries_the_record():
    with open(os.path.join(ROOT, "docs", "data.json")) as fh:
        data = json.load(fh)
    assert data["quark_mass_conventions"] == load()
