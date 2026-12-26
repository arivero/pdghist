# How much does the leptonic angle add to the W mass?

**26 December 2026 · [Issue 6](https://github.com/arivero/pdghist/issues/6) · [Calculation](scripts/joint_electroweak.py) · [Tests](tests/test_joint_electroweak.py)**

Conditioned on the W mass, the effective leptonic angle is **+0.331 standard deviations** from the registered de Vries model and **−0.319** from the Standard Model (SM) reference. Under the independent-input Gaussian scenario, the angle changes twice the log likelihood ratio by **−0.00044**. It barely distinguishes the two in this comparison. The missing joint experimental and theory covariances prevent a unique likelihood statement.

Even with zero experimental error on an independent angle measurement, the two conditional centres would be only **1.52–1.55** of the remaining standard deviations apart at today's W result and the same input and theory errors. A better angle alone has limited reach.

## 1. Freeze the observations

These are retrospective tests. The [W entry on 16 December](https://github.com/arivero/pdghist/commit/dfdfe3f9b8ede949bd2f20d8277d31ce545c28f1) and the [angle entry on 22 December](https://github.com/arivero/pdghist/commit/ddea6828b615a76e57e6b1e2f5d4d9f855332269) postdate the data. Neither observed target is an argument of the prediction functions. Experimental calibration and the choice of models can still depend on earlier measurements.

Use the display strings in [the 2026 summary](https://github.com/arivero/pdghist/blob/ddea6828b615a76e57e6b1e2f5d4d9f855332269/data/2026/summary.yaml), extracted from the 2026.0 database. Masses and widths are in GeV. The errors in parentheses apply to the last digits.

| Row | Value | Source and use |
|---|---:|---|
| W_mass | 80.3625(77) | [W listing p. 1](https://pdg.lbl.gov/2026/listings/rpp2026-list-w-boson.pdf#page=1), evaluation excluding CDF II 2022 |
| W_width | 2.14(5) | [W listing p. 5](https://pdg.lbl.gov/2026/listings/rpp2026-list-w-boson.pdf#page=5), measured pole conversion |
| Z_mass | 91.1879(20) | [Z listing p. 1](https://pdg.lbl.gov/2026/listings/rpp2026-list-z-boson.pdf#page=1), shared input |
| Z_width | 2.4955(23) | [Z listing p. 3](https://pdg.lbl.gov/2026/listings/rpp2026-list-z-boson.pdf#page=3), measured Z pole conversion |
| sin2_theta_eff | 0.23148(12) | [Z listing p. 54](https://pdg.lbl.gov/2026/listings/rpp2026-list-z-boson.pdf#page=54), S044SEF, average from asymmetries |
| t_quark_mass, H_mass | 172.60(27), 125.13(11) | [Database rows](data/2026/summary.yaml), shared radiative inputs |

The [2026 electroweak review](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-standard-model.pdf#page=28) quotes 0.23154(6) as an SM prediction and 0.23150(13) in its separate collider combination [(10.67)](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-standard-model.pdf#page=31). The [review values](data/2026/electroweak.yaml) and the constrained 80.359(5) GeV W fit enter neither side of the test. The LEP–SLD value 0.23153(16) overlaps the angle average. It gets no second vote.

The [2025 W display](https://pdg.lbl.gov/2025/listings/rpp2025-list-w-boson.pdf#page=1) is 80.3692(133), despite a conflicting 80.377(12) numeric field in [the export](data/2025/summary.yaml). The 2026 evaluation adds updated inputs. The [2025 Z listing](https://pdg.lbl.gov/2025/listings/rpp2025-list-z-boson.pdf#page=1) has 91.1880(20), 0.1 MeV higher than 2026, despite the unchanged-Z description in the earlier manuscript. The [2025 angle](https://pdg.lbl.gov/2025/listings/rpp2025-list-z-boson.pdf#page=54) is 0.23148(13). We use 2026 alone for the likelihood, following the [shared-edition rules](data/history_covariance.yaml).

## 2. Reproduce the models

The independent implementation uses the same formulae and constants as the pinned [mass calculation](https://github.com/arivero/physres5/blob/4c981fe03ccfcc811d6cbb6a11caa59e95dc75a3/calculations/ew_scale_tie.py) and [boundary-current calculation](https://github.com/arivero/physres5/blob/4c981fe03ccfcc811d6cbb6a11caa59e95dc75a3/calculations/site_zero_angle.py). The SM W and angle use [Awramik et al.](https://arxiv.org/abs/hep-ph/0311148) and [Dubovyk et al., (3.6), Table 3](https://arxiv.org/abs/1906.08815). Both depend on $M_Z,m_t,M_H,\alpha_s=0.1177(10)$ and $\Delta\alpha_{\rm had}^{(5)}=0.02766(10)$. The last two are the [archived HEPfit input choices](https://github.com/arivero/physres5/blob/4c981fe03ccfcc811d6cbb6a11caa59e95dc75a3/manuscript/sections/03_pole_observable.tex#L284-L286). The leptonic shift is fixed at 0.031497687 and $G_F$ at $1.1663787\times10^{-5}$ in inverse squared GeV. Keep the original loop baseline. The later +3.14 MeV W correction discussed in the [source](https://github.com/arivero/physres5/blob/4c981fe03ccfcc811d6cbb6a11caa59e95dc75a3/notes/electroweak_chain_sources.md#L118) would define a revised comparison.

For observed W and Z values use $\bar M=M/\sqrt{1+(\Gamma/M)^2}$. The de Vries pole is $\bar M_Z\sqrt{x_+(3/4)/x_+(2)}$ with $x_+(J)=(\sqrt{J^2+4J}-J)/2$. It depends only on the Z mass and width. For the site-zero angle set the tower correction to zero and keep SM radiative corrections,
$$
 s_{\rm dV}=s_{\rm SM}(M_W^{\rm SM}/M_W^{\rm dV})^2,\qquad
 s=\sin^2\theta_{\rm eff}^{\ell}.
$$
The W masses **inside this formula** use the running-width convention. Convert the de Vries pole up and the SM fitted mass down by the archived first-order shift $\Gamma_{\rm SM}^2/(2M)$, with the same perturbative width law. Thus the strong coupling and the fitted W theory error also propagate to the de Vries angle. The hypothesis requires a completion with a viable Higgs coupling. [PhysRes5 #8](https://github.com/arivero/physres5/issues/8) addresses that issue.

| Quantity | Observed | de Vries | SM |
|---|---:|---:|---:|
| W pole in GeV | 80.334022 | 80.344627 | 80.327788 |
| Running-width W in GeV | 80.362500 | 80.371925 | 80.355103 |
| Effective leptonic angle | 0.231480 | 0.231433 | 0.231530 |

The historical 80.3747 GeV entry applies the dimensionless ratio directly to the listed Z mass. The registered angle instead uses the pole ratio followed by the SM width conversion, giving 80.371925 GeV. The running-width row here implements this latter model. It is an alternative comparison of the same mass data. Its pulls differ because the primary comparison uses a measured W width and the alternative uses a predicted width.

## 3. Count the input errors once

Use residuals in MeV and millionths of the angle, observation minus prediction. A column $u_i$ contains the two derivatives of those residuals with respect to the same input times its standard error. Compute $C=\sum_i u_i u_i^T$ for independent inputs and add $\rho_{ij}(u_i u_j^T+u_j u_i^T)$ for a correlated pair. Additive missing-order errors of 4 MeV for the SM W and 43 millionths for the SM angle, and 0.5 MeV W interpolation error, enter as separate nuisance parameters **inside** the prediction functions. The dV angle therefore receives both W errors. No rounded total uncertainty from the registrations is added again.

| Input | dV mass | dV angle | SM mass | SM angle |
|---|---:|---:|---:|---:|
| Measured W | 7.703 | 0 | 7.703 | 0 |
| W width | −1.330 | 0 | −1.330 | 0 |
| Measured Z | −1.764 | 10.026 | −2.518 | 14.388 |
| Z width | 0.055 | −0.320 | 0 | 0 |
| Measured angle | 0 | 120 | 0 | 120 |
| Top | 0 | −1.326 | −1.615 | 7.994 |
| Higgs | 0 | −0.115 | 0.050 | −0.405 |
| Strong coupling | 0 | 0.501 | 0.661 | −3.315 |
| Hadronic shift | 0 | −24.398 | 1.820 | −34.915 |
| W missing orders | 0 | −23.041 | −3.993 | 0 |
| W interpolation | 0 | −2.880 | −0.499 | 0 |
| Angle missing orders | 0 | −42.982 | 0 | −43.000 |

The pole residuals are $(-10.605,46.624)$ and $(6.234,-50.283)$. The corresponding $(C_{11},C_{12},C_{22})$ are $(64.214,-17.699,17484.56)$ and $(89.996,-114.898,17750.14)$. In each model use
$$
 z_W=r_1/\sqrt{C_{11}},\quad
 z_{s|W}=\frac{r_2-C_{12}r_1/C_{11}}{\sqrt{C_{22}-C_{12}^2/C_{11}}},
 \qquad r^T C^{-1}r=z_W^2+z_{s|W}^2 .
$$
A singular exact duplicate supplies only one independent observation. A contradiction along a deterministic relation must be flagged separately.

| Comparison | Residual correlation | W pull | Conditional angle pull | Added quadratic form | Total quadratic form |
|---|---:|---:|---:|---:|---:|
| Pole dV | −0.0167 | −1.323 | +0.331 | 0.109 | 1.861 |
| Pole SM | −0.0909 | +0.657 | −0.319 | 0.102 | 0.534 |
| Running-width dV | −0.0170 | −1.193 | +0.332 | 0.110 | 1.534 |
| Running-width SM | −0.0919 | +0.787 | −0.306 | 0.094 | 0.714 |

Because the predictive covariances differ, include the log determinant in a Gaussian comparison. Twice $\log(L_{\rm dV}/L_{\rm SM})$ is −0.98208 for the pole alone and −0.98252 jointly. The extra −0.00044 comes from the two conditional normal densities. The running-width variant gives −0.45664 and −0.46640. These are scenario likelihoods with Gaussian theory errors. They assign no prior odds.

## 4. Which covariance would change the answer?

No full joint covariance was found for the final PDG rows. The [LEP lineshape correlation](https://inspirehep.net/files/645fc835e0fe3bd6c640b15af48d58d3#page=11) and [ATLAS simultaneous fit](https://arxiv.org/pdf/2403.15085#page=27) describe specific combinations. Neither supplies the final matrix. An example of shared calibration is the use of Z events in [the CMS W analysis](https://arxiv.org/pdf/2412.13872#page=9).

Change one **input** correlation at a time as a sensitivity test. The values below are illustrative and do not bound all possible covariances.

| Pair and correlation | dV conditional pull | SM conditional pull | Added twice log likelihood ratio |
|---|---:|---:|---:|
| W and angle, −0.5 | −0.277 | −0.087 | −0.058 |
| W and angle, +0.5 | +1.000 | −0.580 | −0.533 |
| Z and angle, −0.5 | +0.481 | −0.417 | −0.067 |
| Z and angle, +0.5 | +0.193 | −0.233 | +0.030 |
| W and angle missing orders, −0.5 | +0.340 | −0.277 | +0.009 |
| W and angle missing orders, +0.5 | +0.322 | −0.362 | −0.012 |

With fixed marginal errors and unconstrained **residual** correlation $r$, the conditional pull is $(z_s-r z_W)/\sqrt{1-r^2}$. It can vanish at $r=-0.266$ for dV or $-0.574$ for the SM. Near a singular matrix the magnitude can be arbitrarily large. This is a separate mathematical envelope, without a claim that the input model realizes all such pairs jointly.

For a new independent measurement, hold today's W result fixed. The conditional angle centres in millionths are 231436.30 and 231522.32. Their separation is 86.02. Subtract the current experimental angle variance $120^2$ from each conditional variance to obtain the residual standard deviations 55.49 and 56.60. A three-standard-deviation separation at these centres needs a total conditional error below 28.68, so it would also require improving the radiative and calibration inputs. This forecast is conditional on the independent-input scenario.

Run `python3 scripts/joint_electroweak.py` and `python3 -m pytest -q tests/test_joint_electroweak.py` from the repository root. Tests include a correlated synthetic pair, an exact duplicate, an independent measurement and exclusion of both target rows from the prediction functions.

## 5. Can the missing correlations reverse the W comparison?

**Within the following common input family the answer is no.** The angle can add at most 0.04870 to twice the log likelihood ratio, against the W-only contribution of −0.98208. It can substantially strengthen the preference for the SM. One calibration number that can sharply restrict the range is the correlation of the measured angle with the measured W **pole**, including the width conversion. For example, a bound of 0.1 on its absolute value would limit the loss from the angle to 0.330, even allowing the other correlations below to vary freely.

Keep the measured W mass, W width, Z mass and Z width mutually independent as in §3. Allow the angle to correlate with all four. Independently let the correlation $t$ of the W and angle missing orders range over $[-1,1]$. Keep all other input pairs independent. Use the same input correlations in both hypotheses. These are possible Gaussian error models for the retrospective pole comparison. Their extremes carry no empirical probability assignment.

Rotate the two standardized W errors into the direction of their combined pole shift and its orthogonal complement. Only the former enters either residual. Write $c,z,w$ for the angle correlations with this pole direction, the Z mass and the Z width. The full admissible set after projection is
$$
 u=(c,z,w),\qquad \|u\|\le1,\qquad -1\le t\le1 .
$$
Indeed, the Schur complement of the identity block of four experimental errors requires the squared length of the correlation vector to be at most one. Conversely each displayed triple works with zero correlation in the omitted direction. The theory pair forms a separate positive semidefinite block.

For a model with residual $(x,y)$ write $a=C_{11}$, $b=C_{12}$ and $d=C_{22}$. The W variance $a$ stays fixed. For $r=(u,t)$, $b=b_0+p\cdot r$ and $d=d_0+q\cdot r$ have the following slopes, rounded only for display. They follow by adding the shared cross terms of §3. For example, $p_c$ is the measured angle error times the norm of the two measured W shifts.

| Model | $p_c$ | $p_z$ | $p_w$ | $p_t$ | $q_c$ | $q_z$ | $q_w$ | $q_t$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| dV | 938.006 | −211.620 | 6.650 | 0 | 0 | 2406.301 | −76.726 | 1980.702 |
| SM | 938.006 | −302.159 | 0 | 171.708 | 0 | 3453.101 | 0 | 0 |

Put $g=y-xb/a$, $h=d-b^2/a$ and $J=g^2/h+\log h$. Both conditional variances stay positive even at singular input covariances. For instance the independent top and hadronic shifts in §3 span two residual directions in the SM. The dV mass has a nonzero experimental direction and its angle has an independent hadronic shift. The incremental statistic is $G=J_{\rm SM}-J_{\rm dV}$. The [subdivision calculation](scripts/angle_envelope.py) gives
$$
 -37.3941 < G < 0.04870,\qquad
 |c|\le 0.1\ \Longrightarrow\ G>-0.330 .
$$

| $c$ | $z$ | $w$ | $t$ | $G$ |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | −0.000438 |
| −0.38358 | −0.92340 | 0.0138 | −1 | +0.048694 |
| 0.95554535 | −0.29469730 | 0.00930424 | −1 | −37.393921 |

These feasible examples place both endpoints of the unrestricted range close to the bounds. The large negative value uses nearly complete sharing of the angle calibration and perfectly anticorrelated missing orders. It illustrates how a narrow conditional distribution can magnify a residual.

**How the bounds are checked.** Start with a box covering the ball and the theory interval. Discard boxes missing the ball. Subdivide whenever interval evaluation cannot certify $h>0$ throughout a box. Otherwise bound the gradient from
$$
 J_d=1/h-(g/h)^2,\qquad J_b=-2(xg/h+bJ_d)/a,\qquad
 \nabla J=pJ_b+qJ_d.
$$
For box centre $m$ and radii $s$, enclose the gradient of $G$ componentwise in $P\pm E$. The line segment from $m$ to a feasible point stays inside the box. Integrating the gradient, then bounding the linear part once by the box and once by the ball, gives
$$
 G\le G(m)+E\cdot s+
 \min\{ |P|\cdot s,\ \|P_u\|-P_u\cdot m_u+|P_t|s_t\}.
$$
Reverse the two models for a lower bound. Bisect any remaining box until all have passed. The two full checks visited 20,567 and 33,033 boxes. The tighter lower check visited 563. Run `python3 scripts/angle_envelope.py --exact` for rational subdivisions, an integer upper bound for the square root and an upward enclosure of the centre log ratio. The proof fixes the binary64 residuals and sensitivity coefficients computed in §3. It covers the continuous correlation set for those coefficients. Rounding in the original predictions, nonlinear error propagation, other unknown input correlations and model selection fall outside the bound.
