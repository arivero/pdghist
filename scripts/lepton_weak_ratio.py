#!/usr/bin/env python3
"""Lepton/weak double ratio by PDG edition, with a W-mass inversion."""
from math import hypot, sqrt

import yaml

from extract_db import parse_value_text
from pole_covariance import DATA, uncertainty_envelope


# PDG Physical Constants, Table 1.1: G_F [GeV^-2], inverse alpha(0).
CONSTANTS = {
    2023: ((1.1663788e-5, 6e-12), (137.035999084, 0.000000021)),
    2026: ((1.1663785e-5, 6e-12), (137.035999177, 0.000000021)),
}
LEPTONS = ("electron_mass", "muon_mass", "tau_mass")


def measurement(records, key):
    """Read the printed central value in GeV; preserve asymmetric errors as unknown."""
    record = records[key]
    result = parse_value_text(record["value_text"])
    if record.get("limit_type") or result is None or result[0] <= 0:
        raise ValueError(f"Expected a positive measurement for {key}: {record}")
    factor = {"MeV": 1e-3, "GeV": 1.0}[record["unit"]]
    value, up, down = result
    return value * factor, up * factor if up is not None and up == down else None


def normalization(records, relation, constants):
    """Factor multiplying B, and signed contributions to its log uncertainty."""
    (electron, de), (muon, dmu), (tau, dtau) = [measurement(records, key) for key in LEPTONS]
    total = electron + muon + tau
    (gf, dgf), (inverse_alpha, dinverse) = constants
    if relation == "R":
        factor = (6 * tau / total) * sqrt(sqrt(2) * gf)
        derivatives = (-1 / total, -1 / total, (electron + muon) / (tau * total), 0.5 / gf)
        errors = (de, dmu, dtau, dgf)
    elif relation == "alpha B/A":
        factor = 6 / (total * inverse_alpha)
        derivatives = (-1 / total, -1 / total, -1 / total, -1 / inverse_alpha)
        errors = (de, dmu, dtau, dinverse)
    else:
        raise ValueError(f"Unknown normalization: {relation}")
    terms = [d * e if e is not None else None for d, e in zip(derivatives, errors)]
    return factor, terms


def boson_mass(mass, width):
    """Selected mass and partials with respect to the listed mass and width."""
    if width is None:
        return mass, 1.0, 0.0
    scale = hypot(1, width / mass)
    return mass / scale, (1 + 2 * (width / mass)**2) / scale**3, -width / (mass * scale**3)


def ratio(records, relation="R", pole=False):
    """Mass-history central value and independent/minimum/maximum linear errors."""
    factor, log_terms = normalization(records, relation, CONSTANTS[2026])
    mass_terms = []
    difference = 0.0
    for boson, sign in (("Z", 1), ("W", -1)):
        mass, error_mass = measurement(records, boson + "_mass")
        width, error_width = measurement(records, boson + "_width") if pole else (None, 0)
        m, dm, dg = boson_mass(mass, width)
        difference += sign * m**2
        for derivative, error in ((dm, error_mass), (dg, error_width)):
            mass_terms.append(None if error is None else sign * m * derivative * error)
    value = factor * sqrt(difference)
    if None in log_terms or None in mass_terms:
        return value, None
    terms = log_terms + [term / difference for term in mass_terms]
    return value, uncertainty_envelope(value * term for term in terms)


def implied_w(records, relation, constants):
    """Invert the equality in listed masses. Return mass and signed error terms."""
    factor, log_terms = normalization(records, relation, constants)
    mz, dz = measurement(records, "Z_mass")
    predicted = sqrt(mz**2 - factor**-2)
    terms = [term / (factor**2 * predicted) for term in log_terms]
    return predicted, [*terms, mz * dz / predicted]


def load_edition(year):
    return yaml.safe_load((DATA / str(year) / "summary.yaml").read_text())["quantities"]


def main():
    history = {}
    for path in sorted(DATA.glob("*/summary.yaml")):
        year = int(path.parent.name)
        records = load_edition(year)
        if all(key in records for key in (*LEPTONS, "W_mass", "Z_mass")):
            history[year] = records

    print("Mass history at fixed 2026 G_F [GeV^-2] and inverse alpha(0):", CONSTANTS[2026])
    for pole, editions in ((False, history), (True, (2025, 2026))):
        for relation in ("R", "alpha B/A"):
            print(f"\n{relation}, {'pole' if pole else 'listed'} masses")
            print("edition   ratio       independent   minimum      maximum   |1-ratio|/maximum")
            for year in editions:
                value, errors = ratio(history[year], relation, pole)
                if errors is None:
                    print(f"{year}     {value:.8f}   asymmetric inputs")
                else:
                    independent, low, high = errors
                    print(f"{year}     {value:.8f}  {independent:.8f}  {low:.8f}  {high:.8f}   {abs(1-value)/high:.2f}")

    latest = history[2026]
    # The later CMS mass was announced in September 2024. The 2023 inversion
    # uses that edition's constants and no measured W mass.
    cms = 80.3602, 0.0099
    for year, observed, label in ((2023, cms, "CMS"), (2026, measurement(latest, "W_mass"), "PDG 2026")):
        for relation in ("R", "alpha B/A"):
            predicted, terms = implied_w(history[year], relation, CONSTANTS[year])
            residual = observed[0] - predicted
            print(f"\n{year} non-W inputs, {relation}=1: M_W = {predicted:.7f} GeV")
            print("  implied mass standard errors (independent, min, max) [MeV]:",
                  " ".join(f"{e*1000:.3f}" for e in uncertainty_envelope(terms)))
            independent, low, high = uncertainty_envelope([*terms, -observed[1]])
            print(f"  {label} minus implied [MeV]: {residual*1000:.3f}; "
                  f"standard errors {independent*1000:.3f} [{low*1000:.3f}, {high*1000:.3f}]; "
                  f"|residual|/maximum = {abs(residual)/high:.2f}")


if __name__ == "__main__":
    main()
