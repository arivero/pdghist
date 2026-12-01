#!/usr/bin/env python3
"""Trace pion normalization through the decay reviews, lattice scale and beta decay."""
from math import hypot, pi, sqrt

import yaml

from lepton_weak_ratio import CONSTANTS, LEPTONS, load_edition, measurement
from pole_covariance import DATA, uncertainty_envelope


def predicted_decay_constant(r, trace):
    """F from the positive inverse Koide branch at C_pi=1/2, plus dF/dr."""
    if r < 1:
        raise ValueError("The chosen branch requires m_b >= m_s")
    t = sqrt(r)
    radical = sqrt(3 * (t*t + 4*t + 1))
    # Rationalized smaller root of 2(1+t+t^2)b^2 - 6(1+t)b + 3 = 0.
    b = 3 / (3 * (1 + t) + radical)
    s = t * b
    d = 3 - s - b
    value = (trace / 3) * (d * s * b)**(2/3)
    db_dt = -(b*b / 3) * (3 + 3 * (t + 2) / radical)
    ds_dt = b + t * db_dt
    dd_dt = -ds_dt - db_dt
    dlog_dr = (db_dt / b + ds_dt / s + dd_dt / d) / (3 * t)
    return value, value * dlog_dr


def product_from_rate(rate, muon, gf):
    """P=f_pi |V_ud| in MeV; gf in GeV^-2, masses in MeV and lifetime in ns."""
    pion = rate["charged_pion_mass"][0]
    delta = rate["radiative_correction"][0]
    gamma = rate["branching_fraction"][0] / (rate["lifetime_ns"][0] * 1e-9)
    phase_space = (1 - (muon / pion)**2)**2
    return sqrt(8*pi * rate["hbar_MeV_s"] * gamma /
                ((gf * 1e-6)**2 * muon**2 * pion * phase_space * (1 + delta)))


def residual_errors(product_term, ratio_term, trace_terms, beta_term, scale_term):
    """Sharp envelopes with unrestricted and with scale-only cross-covariance."""
    unrestricted = uncertainty_envelope([product_term, ratio_term, *trace_terms, beta_term])
    external = hypot(product_term, beta_term)
    remainder = sqrt(ratio_term**2 - scale_term**2 + sum(x*x for x in trace_terms))
    scale_only = (hypot(remainder, external - scale_term),
                  hypot(remainder, external + scale_term))
    return unrestricted, scale_only


def main():
    data = yaml.safe_load((DATA / "pion_decay_calibration.yaml").read_text())
    records = load_edition(2026)
    leptons = [measurement(records, key) for key in LEPTONS]
    trace = 1000 * sum(m for m, _ in leptons)
    muon = 1000 * leptons[1][0]
    rate = data["pion_rate"]
    rate_product = product_from_rate(rate, muon, CONSTANTS[2026][0][0])
    fraction, dfraction = rate["branching_fraction"]
    lifetime, dlifetime = rate["lifetime_ns"]
    correction, dcorrection = rate["radiative_correction"]
    rate_error = 0.5 * rate_product * hypot(dfraction / fraction, dlifetime / lifetime)
    radiative_error = 0.5 * rate_product * dcorrection / (1 + correction)
    print(f"2026 inclusive rate reconstruction: f_pi |V_ud| = {rate_product:.6f} MeV, "
          f"rate error {rate_error:.5f}, radiative error {radiative_error:.5f}")
    rows = [dict(zip(data["history_columns"], row)) for row in data["history"]]
    print("edition  f_pi |V_ud| (MeV)  V_ud(beta)  reconstructed f_pi (MeV)  printed")
    for row in rows:
        print(f"{row['edition']}     {row['product']:.2f}              {row['beta']:.5f}     "
              f"{row['product']/row['beta']:.5f}                  {row['printed_fpi']:.2f}")
    row = rows[-1]
    lattice = data["lattice"]
    r, dr = lattice["mass_ratio"]
    f_old, df_old = lattice["scale_input"]
    dr_scale = lattice["mass_ratio_error_from_scale"]
    f, slope = predicted_decay_constant(r, trace)
    v = row["product"] / f
    dv_r = abs(v * slope / f) * dr
    dv_scale = dv_r * dr_scale / dr
    dv_trace = [v * (1000*e) / trace for _, e in leptons]
    dv_product = hypot(row["rate_error"], row["radiative_error"]) / f
    print(f"\nF(r,trace) = {f:.6f} MeV, dF/dr = {slope:.6f} MeV, |V_ud| required = {v:.7f}")
    print(f"  |dV| from product, r, trace: {dv_product:.7f}, {dv_r:.7f}, {hypot(*dv_trace):.7f}")
    response = abs(slope * dr_scale / df_old)
    elasticity = response * f_old / f
    print(f"  |dF/df_old| ~ {response:.5f}, |d ln F/d ln f_old| ~ {elasticity:.5f}")
    print(f"  common fractional product response d ln(V_req)/d ln(P): "
          f"{1-elasticity:.5f} or {1+elasticity:.5f}")
    print(f"  |shift of F| from {f_old:.2f} to {row['printed_fpi']:.2f} MeV: "
          f"~{abs(row['printed_fpi']-f_old)*response:.5f} MeV")
    comparators = {"pion review, nuclear": (row["beta"], row["beta_error"]),
                   "CKM review, nuclear": data["ckm_review_nuclear"]}
    for name, (beta, dbeta) in comparators.items():
        delta = v - beta
        errors, scale_only = residual_errors(dv_product, dv_r, dv_trace, dbeta, dv_scale)
        independent, low, high = errors
        print(f"  {name}: residual {delta:+.7f}, independent {independent:.7f}, "
              f"all [{low:.7f},{high:.7f}], scale-only [{scale_only[0]:.7f},{scale_only[1]:.7f}], "
              f"min distance {abs(delta)/high:.2f}")
    delta = data["pion_rate"]["radiative_correction"][0]
    needed = (1+delta) * (v/row["beta"])**2 - 1
    print(f"  delta_pi required at fixed lattice result and nuclear beta: {needed:.6f}")

    neutron = data["neutron"]
    ga, stat_ga, syst_ga = neutron["axial_ratio_magnitude"]
    delta_r, ddelta_r = neutron["delta_R"]
    numerator = neutron["master_numerator_s"]
    numerator2, dn2 = neutron["two_loop_numerator_s"]
    short, dshort = neutron["two_loop_short_distance"]
    long, dlong = neutron["two_loop_long_distance"]
    prescriptions = [
        ("PDG", numerator / (1 + delta_r), [ddelta_r / (1 + delta_r)]),
        ("two-loop", numerator2 / ((1 + short) * (1 + long)),
         [dn2 / numerator2, dshort / (1 + short), dlong / (1 + long)]),
    ]
    obs, stat, syst_up, syst_down = neutron["measured_lifetime_s"]
    for name, coefficient, relative_errors in prescriptions:
        tau = coefficient / (v**2 * (1 + 3*ga**2))
        dv_terms = [dv_product, dv_r, *dv_trace]
        terms = [2 * tau * dv / v for dv in dv_terms]
        terms.extend(tau * e for e in relative_errors)
        terms.append(tau * 6*ga / (1 + 3*ga**2) * hypot(stat_ga, syst_ga))
        # Larger reported side supplies a conservative symmetric lifetime error.
        terms.append(hypot(stat, max(syst_up, syst_down)))
        independent, _, high = uncertainty_envelope(terms)
        print(f"  {name} implied neutron lifetime {tau:.4f} s, "
              f"UCNtau minus implied {obs-tau:+.4f} s, "
              f"independent {independent:.4f} s, maximum {high:.4f} s")
        print(f"  {name} neutron |V_ud| from UCNtau and PERKEO III: "
              f"{sqrt(coefficient / (obs * (1 + 3*ga**2))):.7f}")


if __name__ == "__main__":
    main()
