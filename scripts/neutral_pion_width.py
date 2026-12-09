"""Test the historical cubic Z-width rescaling against the neutral-pion two-photon width."""
from math import hypot, pi, sqrt

import yaml

from lepton_weak_ratio import CONSTANTS, load_edition, measurement
from pole_covariance import DATA, uncertainty_envelope


def main():
    edition = 2026
    records = load_edition(edition)
    mz, dmz = measurement(records, "Z_mass")
    gz, dgz = measurement(records, "Z_width")
    listings = yaml.safe_load((DATA / str(edition) / "masses.yaml").read_text())
    assert listings["unit"] == "GeV"
    pion = next(p for p in listings["particles"] if 111 in p["mc_ids"])
    mass, dmass = pion["mass"]["value"], pion["mass"]["error_pos"]
    scaled = 1e9 * gz * (mass/mz)**3   # eV
    sigma, low, high = uncertainty_envelope(
        (scaled*dgz/gz, 3*scaled*dmass/mass, -3*scaled*dmz/mz))
    gf, inverse_alpha = (entry[0] for entry in CONSTANTS[edition])
    v = (sqrt(2)*gf)**-0.5
    cz = 12*pi*v*v*gz/mz**3
    equivalent_f = 1000*v*sqrt(3/cz)/(4*pi*inverse_alpha)
    anomaly = 1e9*mass**3/(64*pi**3*inverse_alpha**2*0.09228**2)
    # Larin et al. (2020), combined PrimEx I and II partial width, in eV.
    primex, primex_error = 7.802, hypot(0.052, 0.105)
    residual = (scaled-primex)/hypot(sigma, primex_error)

    print(f"PDG {edition}, listed Z mass and total width")
    print(f"Scaled Z width: {scaled:.6f} +/- {sigma:.6f} eV (independent inputs)")
    print(f"Marginal-only sigma range: [{low:.6f}, {high:.6f}] eV")
    print(f"Listed total neutral-pion width: {1e9*pion['width']['value']:.3f} eV")
    print(f"PrimEx two-photon width: {primex:.3f} +/- {primex_error:.3f} eV")
    print(f"Scaled minus PrimEx: {scaled-primex:.4f} eV ({residual:.2f} sigma)")
    print(f"C_Z = {cz:.5f}; equivalent F = {equivalent_f:.3f} MeV")
    print(f"Leading anomaly width for F = 92.28 MeV: {anomaly:.4f} eV")


if __name__ == "__main__":
    main()
