# Comparing the cubic Z-width rescaling with the neutral pion

Rivero proposed comparing $\Gamma_Z(m_{\pi^0}/M_Z)^3$ with the neutral-pion width in 2005. The December 2026 *Flavor–Color Kähler Cosets* manuscript by the Carbon–Neon–Fable–Astra Collaboration ([§6.3](https://github.com/arivero/chatpublic/blob/27b30b5eaeead5a6cf4c863aa211c5bfb9edb220/discussions/2026-10-11-quark-antiquark-open-string/references/received-2026-12-09/fc.tex#L344)) suggested testing the corresponding two-photon normalization. This is a retrospective comparison. [Original scale relation, Eq. (1)](https://arxiv.org/abs/hep-ph/0507144)

| Input | Value used | Source and convention |
|---|---:|---|
| $M_Z,\ \Gamma_Z$ | $91.1879(20),\ 2.4955(23)$ GeV | 2026 PDG printed listing values, running-width mass convention, total Z width. [Edition summary](../summary.yaml) |
| $m_{\pi^0}$ | $0.1349768(5)$ GeV | PDG mass-width file, particle 111. The width in the same row is a **total** width. [Edition mass file](../masses.yaml) |
| $\Gamma_{\pi^0\gamma\gamma}$ | $7.802\pm0.052_{\rm stat}\pm0.105_{\rm syst}$ eV | Combined PrimEx I and II partial width. The second experiment alone gave $7.798$ eV. [Larin et al., abstract and final combined result](https://doi.org/10.1126/science.aay6641) |
| $\alpha(0)^{-1},G_F$ | $137.035999177,\ 1.1663785\times10^{-5}$ GeV$^{-2}$ for $G_F$ | PDG 2026 physical constants. [Constants and source convention](../../../scripts/lepton_weak_ratio.py) |

The listed-mass comparison gives $8.09326$ eV. The independent-input linear error is $0.00748$ eV, from the fractional sensitivities $1,3,-3$ to $\Gamma_Z,m_{\pi^0},M_Z$. The script also prints the sharp first-order envelope over unknown correlations. Relative to the PrimEx partial width the difference is $+0.2913$ eV, or $2.48$ combined standard errors using independent experiments and the quoted PrimEx error components in quadrature. The PDG total pion width (7.81 eV in the mass file) and the PrimEx partial width must not be combined as independent measurements.

With $v=(\sqrt{2}G_F)^{-1/2}$ and $C_Z=12\pi v^2\Gamma_Z/M_Z^3$, equating the rescaling to the leading anomaly formula gives
$$
 F_{\rm eq}=\frac{\alpha(0)}{4\pi}\sqrt{\frac{3}{C_Z}}\,v
 =90.30\ {\rm MeV}.
$$
The reference $F_\pi=92.28$ MeV gives $\Gamma_{\rm LO}=\alpha(0)^2m_{\pi^0}^3/(64\pi^3 F_\pi^2)=7.7493$ eV. Goity, Bernstein and Holstein obtain $8.10(8)$ eV in a chiral and $1/N_c$ calculation which includes isospin-breaking mixing. Agreement of the scaled Z width with that calculation supplies no common dynamical origin for the two widths. [Chiral calculation](https://arxiv.org/abs/hep-ph/0206007) · [Reproduce the comparison](../../../scripts/neutral_pion_width.py)
