"""Checks of the frozen decay and mass-response inputs (issue #5).

They read only the committed YAML, so they run without the PDG database.
"""
import sys
from pathlib import Path

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import decay_inputs as di

DIR = Path(di.OUT)


def load(name):
    return yaml.safe_load((DIR / name).read_text())


@pytest.mark.parametrize("edition", [2025, 2026])
def test_derived_widths_and_charge_balance(edition):
    doc = load(f"{edition}.yaml")
    assert doc["edition"] == edition
    assert di.check(doc)


def test_independent_width_values():
    doc = load("2026.yaml")
    hbar, year = 6.582119569e-25, 365.25 * 86400
    assert doc["particles"]["n"]["total_width_GeV"] == pytest.approx(hbar / 878.3, rel=1e-12)
    assert doc["particles"]["Lambda"]["total_width_GeV"] == pytest.approx(hbar / 2.617e-10, rel=1e-12)
    lim = doc["limits"]
    assert lim["p_to_e+_pi0"]["partial_width_upper_GeV"] == pytest.approx(hbar / (2.4e34 * year), rel=1e-12)
    assert lim["Lambda_to_pi-_e+"]["partial_width_upper_GeV"] == pytest.approx(4e-7 * hbar / 2.617e-10, rel=1e-12)


def test_kaon_and_lepton_orientation():
    """The e+ K- and e- K+ neutron rows are separate PDG entries with
    different limits; the Lambda rows carry the charges in their names."""
    lim = load("2026.yaml")["limits"]
    a, b = lim["n_to_e+_K-"], lim["n_to_e-_K+"]
    assert a["lifetime_row"] == "S016T08" and a["lifetime_row_description"] == "tau(N --> e+ K)"
    assert b["lifetime_row"] == "S016T40" and b["lifetime_row_description"] == "tau(n --> e- K+)"
    assert (a["partial_lifetime_lower_yr"], b["partial_lifetime_lower_yr"]) == (1.7e31, 3.2e31)
    assert (a["delta_B_minus_L"], b["delta_B_minus_L"]) == (0, -2)
    assert "K- e+" in lim["Lambda_to_K-_e+"]["ratio_row_description"]
    assert "K+ e-" in lim["Lambda_to_K+_e-"]["ratio_row_description"]
    for key, row in lim.items():
        if "final" in row:
            assert row["charge_balance"] == 0, key
            assert row["invisible_lepton_charge_resolved"] == ("nu?" not in row["final"]), key


def test_bound_and_free_targets_are_labelled():
    lim = load("2026.yaml")["limits"]
    for key, row in lim.items():
        if row["type"] == "partial_lifetime_lower_limit" and row["initial"] == "n":
            assert "bound" in row["target"], key
    assert lim["free_n_to_e+_pi-"]["type"] == "total_width_budget"


def test_physical_masses_only():
    for name, p in load("2026.yaml")["particles"].items():
        assert p["mass_definition"].startswith("physical mass"), name
    assert load("2026.yaml")["particles"]["B_plus"]["kind"] == "meson"


def test_matches_physres2_width_inputs():
    """physres2 results/goldstino-pairs/widths.py at 89989b6 quotes the 2026
    summary tables in GeV and seconds."""
    p = load("2026.yaml")["particles"]
    masses = {"e": 0.00051099895069, "mu": 0.1056583755, "tau": 1.77693,
              "pi_plus": 0.13957039, "K_plus": 0.493677, "B_plus": 5.27941}
    lifetimes = {"pi_plus": 2.6033e-8, "K_plus": 1.2380e-8, "B_plus": 1.637e-12,
                 "tau": 290.3e-15}
    for k, v in masses.items():
        assert p[k]["mass_GeV"] == pytest.approx(v, rel=1e-12), k
    for k, v in lifetimes.items():
        assert p[k]["mean_life"]["value"] == pytest.approx(v, rel=1e-12), k


def test_post_edition_updates():
    ed = load("2026.yaml")
    up = load("updates.yaml")
    assert up["supersedes_edition"] == 2026
    for key, row in up["entries"].items():
        assert row["edition_value_yr"] == ed["limits"][key]["partial_lifetime_lower_yr"]
        weaker = row["partial_lifetime_lower_yr"] < row["edition_value_yr"]
        assert row["direction"].startswith("weaker" if weaker else "stronger")
        width = ed["conventions"]["hbar_GeV_s"] / (row["partial_lifetime_lower_yr"]
                                                   * ed["conventions"]["year_s"])
        assert row["partial_width_upper_GeV"] == pytest.approx(width, rel=1e-12)


def test_edition_diff_lists_known_changes():
    d = load("diff_2025_2026.yaml")
    changed = {r["quantity"] for r in d["changes"]}
    assert {"n.mean_life", "B_plus.mean_life", "p.mass"} <= changed
    assert not any(q.endswith(".limit") for q in changed)
