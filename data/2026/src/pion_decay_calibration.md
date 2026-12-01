# The pion decay product and the lattice scale used for the inverse mass test

## What the pion width measures

Write $P=f_{\pi^+}|V_{ud}|$. The PDG charged-current convention is
$\langle 0|\bar d\gamma_\mu\gamma_5 u|\pi^+(p)\rangle=i f_{\pi^+}p_\mu$,
with $f_{\pi^+}$ near 130 MeV. The radiation-inclusive muonic partial width is

$$\Gamma_{\mu[\gamma]}=
\frac{G_F^2 m_\mu^2 m_{\pi^+}}{8\pi}
\left(1-\frac{m_\mu^2}{m_{\pi^+}^2}\right)^2 P^2(1+\delta_\pi).$$

The 2026 branching fraction $0.9998770(4)$ divided by the lifetime
$26.033(5)$ ns gives the rate. With $m_{\pi^+}=139.57039(18)$ MeV,
the edition's muon mass and $G_F$, and $\delta_\pi=0.0176(21)$,
this gives $P=127.129678$ MeV. Propagating the branching fraction and
lifetime gives 0.01221 MeV. Propagating the radiative factor gives
0.13118 MeV. The published product is
$127.13(1)_{\rm rate}(13)_{\rm rad}$ MeV. The dominant error comes from
the structure-dependent radiative correction. The charged-current convention
and the electromagnetic subtraction are part of the definition of the
inferred QCD decay constant. A chiral convention using $F_\pi=f_\pi/\sqrt{2}$
requires the corresponding change in the model coefficient.
[PDG 2026, Eqs. 71.1–71.6 and 71.10](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-pseudoscalar-meson-decay-cons.pdf) ·
[Charged-pion mass](mass_width.mcd) · [Lepton masses](../summary.yaml) ·
[Fermi constant and units](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-phys-constants.pdf)

| Pion review editions | $P$ (MeV), rate and radiative errors | Nuclear $\lvert V_{ud}\rvert$ used | Reconstructed $P/\lvert V_{ud}\rvert$ (MeV) | Printed decay constant (MeV) |
|---|---:|---:|---:|---:|
| [2016](https://pdg.lbl.gov/2016/reviews/rpp2016-rev-pseudoscalar-meson-decay-cons.pdf), [2018](https://pdg.lbl.gov/2018/reviews/rpp2018-rev-pseudoscalar-meson-decay-cons.pdf) | 127.13(2)(13) | 0.97417(21) | 130.50084 | 130.50(1)(3)(13) |
| [2020](https://pdg.lbl.gov/2020/reviews/rpp2020-rev-pseudoscalar-meson-decay-cons.pdf) | 127.13(2)(13) | 0.97420(21) | 130.49682 | 130.50(2)(3)(13) |
| [2022](https://pdg.lbl.gov/2022/reviews/rpp2022-rev-pseudoscalar-meson-decay-cons.pdf) | 127.13(2)(13) | 0.97373(31) | 130.55981 | 130.56(2)(3)(13) |
| [2024](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-pseudoscalar-meson-decay-cons.pdf), [2026](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-pseudoscalar-meson-decay-cons.pdf) | 127.13(1)(13) | 0.97373(31) | 130.55981 | 130.56(2)(4)(13) |

The last column transcribes each edition's errors on rate, nuclear input and
radiative correction in that order. In 2022 its quoted beta error of
0.03 MeV is smaller than the 0.04157 MeV obtained from that edition’s
$0.97373(31)$. The 2024 and 2026 reviews print 0.04 MeV. The 2026 rate
component also comes out to 0.01254 MeV after division by $|V_{ud}|$,
compared with 0.02 MeV in the printed decay constant. The calculations
below use the errors on the product and beta input directly. The two
endpoints use identical printed branching fractions, lifetimes and radiative
corrections. The shift of about 0.06 MeV follows from the revised nuclear
normalization. In the 2026 review the distinct FLAG three-flavour lattice
average is $130.2(8)$ MeV. The review enlarges its error for possible charm
sea effects to obtain its preferred $130.2(1.2)$ MeV. These determinations
carry different information from the width divided by nuclear beta decay.
[PDG 2026, Table 71.1 and Eqs. 71.14, 71.23](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-pseudoscalar-meson-decay-cons.pdf)

## The normalization implied by the inverse mass test

Let $r=m_b/m_s$, $T=m_e+m_\mu+m_\tau$ and $t=\sqrt r$. Impose inverse
Koide $K=2/3$, lepton-trace matching and a pion coefficient $C_\pi=1/2$.
The ordered positive square-root charges obey
$b=3/[3(1+t)+\sqrt{3(t^2+4t+1)}]$, $s=tb$, $d=3-(1+t)b$. The implied
decay constant and CKM element are then

$$F(r,T)=\frac{T}{3}(dsb)^{2/3},\qquad V_* = P/F(r,T).$$

Using the four-flavour lattice $r=53.94(12)$ and 2026 $T=1883.099374$ MeV
gives $F=129.958394$ MeV, $\partial F/\partial r=-0.574578$ MeV,
and **$V_*=0.9782362$**. Division by $F$ uses the measured decay product
directly. The nuclear $V_{ud}$ used in the published 2026 $f_\pi$ enters
as a comparator. Its historical predecessor enters the lattice calibration.
The standard-error contributions to $V_*$ from $P$, $r$ and the lepton
trace are 0.0010033, 0.0005190 and 0.0000468, respectively.
[Bazavov et al., Eq. 5.7](https://arxiv.org/abs/1802.04248) ·
[PDG 2026 input masses](../summary.yaml) · [Reproduction script](../../../scripts/pion_decay_vud.py)

| Nuclear comparator in 2026 | $V_*-\lvert V_{ud}\rvert_\beta$ | Independent error | Error with only the lattice scale shared | Unrestricted error range |
|---|---:|---:|---:|---:|
| Pion review, Hardy–Towner, 0.97373(31) | +0.0045062 | 0.0011723 | 0.0009592–0.0013522 | 0.0001275–0.0018790 |
| CKM review, Eq. 12.7, 0.97367(32) | +0.0045662 | 0.0011750 | 0.0009618–0.0013550 | 0.0001175–0.0018890 |

The first row tests the same inputs as the printed decay constant. Its
residual is 3.84 independent standard errors and at least 2.40 over all
admissible correlations between the quoted input marginals. The two
nuclear estimates reuse superallowed transitions. Combining these rows
would double count their underlying measurements. At fixed lattice result
and measured rate, eliminating the first residual by changing only the
pion radiative factor would require
$(1+\delta_\pi)(V_*/V_\beta)^2-1=0.027040$.
A change to the common historical correction would also change the lattice
calibration, as quantified below.
[Hardy and Towner, 2020](https://doi.org/10.1103/PhysRevC.102.045501) ·
[PDG pion review](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-pseudoscalar-meson-decay-cons.pdf) ·
[PDG CKM review](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-ckm-matrix.pdf)

## How much of the older scale survives in the mass ratio?

Bazavov et al. set the overall scale with $f_0=130.50(13)$ MeV from the
2016 extraction, then tune the quark masses using physical meson masses.
Their final Eq. 5.7 splits the error on $r$ into $0.06$ statistical, $0.10$
systematic, $0.01$ from $\alpha_s$ and $0.05$ from the external PDG $f_0$.
Table I lists internal scale setting and tuning (0.16%) separately from
the external $f_0$ (0.10%). Table IV gives correlations among lattice outputs.
It supplies neither the sign of the external response nor its cross-edition
covariance with nuclear beta decay. The analysis defines a pure-QCD quark
mass convention through its electromagnetic subtractions on $K^0,D_s,B_s$.
[Bazavov et al., Sec. II, Tables I and IV, Eq. 5.7](https://arxiv.org/pdf/1802.04248)

The magnitude inferred from the rounded scale component is
$|\partial r/\partial f_0|\simeq 0.05/0.13=0.385$ MeV$^{-1}$ and hence
$|\partial F/\partial f_0|\simeq0.221$. Retuning the central scale by
0.06 MeV would move $F$ by about 0.013 MeV to first order, compared with
the 0.601 MeV offset. For a common multiplicative change in both editions'
pion product at fixed older nuclear input, $f_0=P_{2016}/V_{2016}$ gives

$$\frac{\partial\ln V_*}{\partial\ln P_{\rm common}}
=1-\frac{f_0}{F}\frac{\partial F}{\partial r}\frac{\partial r}{\partial f_0}
\simeq 1\pm0.222.$$

Thus conditioning on the old scale would miss up to about 22% of the
*sensitivity to the shared product*. The lattice publication's rounded
components support an approximate response magnitude. A sign and a new
central lattice result would require the original fit response or a refit.

All standard errors above use linear propagation. For the unrestricted
range, each absolute derivative times its input error is a vector length.
For lengths $u_i$ the maximum is $\sum u_i$ and the minimum is
$\max(0,2\max u_i-\sum u_i)$. Here the published product's rate and theory
errors combine in quadrature to define its marginal error. For the
scale-only range, assume the present pion product and beta comparator
are independent, that all other lattice errors and the lepton masses are
independent of them and each other, and that only the old external scale
component may correlate with their *joint residual*. If $a$ is the
quadrature error from $P/F-V_\beta$ at fixed $F$, $s$ the contribution from
$\sigma_{r,\mathrm{scale}}=0.05$, and $b$ the independent remainder, the
extremal errors are $\sqrt{b^2+(a\pm s)^2}$. The remainder uses the
published total $\sigma_r=0.12$ with the scale variance subtracted. These
are sharp bounds for this covariance model at the quoted precision.
The unrestricted column allows other shared systematics.

## A neutron-lifetime comparison

PERKEO III measured $|g_A/g_V|=1.27641(45)_{\rm stat}(33)_{\rm syst}$.
UCNτ measured $\tau_n=877.83(22)_{\rm stat}{}^{+0.20}_{-0.17}\ {}_{\rm syst}$
s from the combined 2017–2022 campaigns. Both publications postdate
the 2018 lattice analysis. For the neutron prescription printed in PDG
Eq. 67.5,

$$\tau_{n,*}=\frac{5099.33\ {\rm s}}
{V_*^2(1+3|g_A/g_V|^2)(1+\Delta_R)},\qquad \Delta_R=0.03983(27),$$

the pion relation implies **870.4024 s**. UCNτ gives a +7.4276 s
residual. Its independent-input standard error is 2.1415 s, and the
largest first-order error over all correlations is 3.9473 s. Both use the
larger side of the UCNτ systematic uncertainty and combine statistics and
systematics within each experiment. The observed UCNτ lifetime in
this same prescription gives $|V_{ud}|=0.9740888$. The comparison
holds out the neutron lifetime and uses one specified radiative
prescription. The hypotheses were selected retrospectively.
[PERKEO III, 2019](https://arxiv.org/abs/1812.04666) ·
[UCNτ combined measurement, 2025](https://doi.org/10.1103/PhysRevC.111.045501) ·
[PDG neutron master formula](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-vud-vus.pdf) ·
[Cirigliano et al., Eq. A.8](https://arxiv.org/abs/2208.11707)

An independent radiative calculation separates short- and long-distance
effects in its own convention. Its Eq. 28 gives the lifetime coefficient
$5263.284(17)\,{\rm s}/[(1+0.04537(27))(1+0.02704(7))]$.
With the same pion, PERKEO III and UCNτ inputs this gives 870.0991 s
and a residual of +7.7309 s. The independent standard error is 2.1415 s,
and the largest is 4.0069 s. The measured lifetime gives $|V_{ud}|=0.9739191$,
consistent with the paper's Eq. 29 to 0.00002 with the updated
input lifetime (877.82 s in their example). The two prescriptions
share the decay measurements and describe the same comparison.
[Vander Griend et al., Eqs. 28–29](https://arxiv.org/abs/2501.17916)

Source coverage on 1 December 2026 comprises the rate and normalization
sections of the six linked PDG editions, the two 2026 CKM reviews,
the lattice input and error tables, and the neutron measurements above.
Numerical extractions used the displayed values and PDF text. The
machine-readable inputs and the script reproduce the tables.
[Data](../../pion_decay_calibration.yaml) · [Script](../../../scripts/pion_decay_vud.py)
