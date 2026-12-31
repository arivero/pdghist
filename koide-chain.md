# Two Koide reconstructions and a withheld top

[Interactive edition tables and plots](https://arivero.github.io/pdghist/predictions.html#koide-chain) ·
[Calculation](docs/koide-chain.js) · [Regression tests](tests/koide_chain.js)

With the [printed 2026 inputs](https://pdg.lbl.gov/2026/tables/rpp2026-sum-quarks.pdf),
the lower reconstruction agrees with $c+s$ to 0.185 MeV. The upper one falls
short by 13.778 MeV using the direct top. The agreement of the first relation
depends on using the listed masses at their different scales.

## Which relation was proposed when?

- **21 November 2011.** [Rivero, §2, pp. 2–3](https://arxiv.org/pdf/1111.7232#page=3)
  continued the positive heavy tuple of Rodejohann and Zhang with
  $(-\sqrt{s},\sqrt{c},\sqrt{b})$. His descent used $t,b$ to obtain
  1.356 GeV for the middle mass. The 173.263947 GeV ascent on p. 3 starts
  from leptons. Section 3 discusses the idealized zero-up seed.
  [Archive date](https://arxiv.org/abs/1111.7232)
- **June 2026.** [Rivero, *Phys. Lett. B* 877, 140510, §5, Eq. (10)](https://doi.org/10.1016/j.physletb.2026.140510)
  gives $\sqrt b=3\sqrt s+\sqrt c$. With $s=93.5$ and $c=1273$ MeV from
  2025, this gives 4184.504 MeV. The historical [bottom card](https://arivero.github.io/pdghist/)
  keeps its 4.1845 GeV reference. With 2026 inputs it gives
  $4172.27\pm9.89$ MeV under the independent-input model below, against 4186 MeV.
  [Equation and printed comparison](https://arxiv.org/pdf/2606.10060#page=3)
- **31 December 2026, date of this page entry.** Test $C=c+s$ in both heavy
  tuples by comparing two reconstructions to the same sum. The charge is
  $\sqrt{c+s}$. This date records the comparison here and makes no claim to
  first priority. The substitution leaves Eq. (10) and the existing $K$ curves
  intact. None of the edition replays is a forecast made before top discovery.

## Construction

Write $s,c,b,t$ for positive masses in a common unit and $q_i=\pm\sqrt{m_i}$.
For $\sum_i q_i\ne 0$ define

$$
K(q)=\frac{\sum_i q_i^2}{(\sum_i q_i)^2}.
$$

With two signed charges $a,z$ fixed, $K(a,x,z)=2/3$ gives

$$
x^2-4(a+z)x+a^2+z^2-4az=0,\qquad
x=2(a+z)\pm\sqrt{3(a^2+4az+z^2)}.
$$

Use the smaller root $x$ and require $x>0$ **before** squaring. For the input
hierarchies here this is the smaller positive solution. Write $F(a,z)=x^2$.
The subscripts on $C$ label the tuples. Both take the minus sign in the quadratic.

$$
C_-=F(-\sqrt{s},\sqrt b),\qquad C_+=F(\sqrt t,\sqrt b),\qquad
\Delta_\pm=C_\pm-(c+s).
$$

For fixed $\sqrt b,\sqrt{C_-}$ the two solutions for the remaining charge
sum to $4(\sqrt b+\sqrt{C_-})$. One is $-\sqrt s$. The other gives

$$
t_*=\left[\sqrt{s}+4(\sqrt b+\sqrt{C_-})\right]^2.
$$

Only $s,b$ enter $t_*$. Charm tests the proposed interpretation of $C$.
The top is withheld until evaluating $C_+$ and $t_*-t$. On the regular branch,
$C_-=C_+$ and $t_*=t$ express the same condition. The split and the top
residual cannot count as two independent tests.

## Printed thresholds

The [2026 summary](data/2026/summary.yaml) gives $s=92.9\pm0.7$,
$c=1272.9\pm4.5$, $b=4186\pm6$ MeV at 90% confidence. These are MS-bar
masses at 2 GeV, $m_c$ and $m_b$, respectively. The
[direct top](https://pdg.lbl.gov/2026/listings/rpp2026-list-t-quark.pdf#page=9)
is $172.60\pm0.27$ GeV. Inserting a measured top here chooses an empirical
comparison convention. The algebra by itself supplies no mass-scheme conversion.

| 2026 direct comparison | Central | Independent σ | Model 90% interval | σ range over correlations |
|---|---:|---:|---:|---:|
| $c+s$ (MeV) | 1365.800 | 2.769 | 1361.246–1370.354 | 2.310–3.161 |
| $C_-$ (MeV) | 1365.615 | 4.757 | 1357.790–1373.440 | 4.462–5.035 |
| $C_+$ (MeV) | 1352.022 | 5.813 | 1342.461–1361.584 | 3.614–7.384 |
| $\Delta_-$ (MeV) | −0.185 | 5.124 | −8.614 to 8.243 | 1.301–7.346 |
| $\Delta_+$ (MeV) | −13.778 | 6.439 | −24.368 to −3.187 | 0.452–10.545 |
| $C_--C_+$ (MeV) | 13.592 | 7.583 | 1.119–26.065 | 0–12.419 |
| $t_*$ (GeV) | 173.266 | 0.256 | 172.846–173.687 | 0.126–0.339 |
| $t_*-t$ (GeV) | 0.666 | 0.372 | 0.055–1.278 | 0–0.609 |

The residual is about 1.79 nominal standard errors for independent inputs.
Its 90% interval can include zero when input correlations change. For example,
the upper allowed σ is 0.609 GeV. The direct and cross-section comparisons
use the same $t_*$ and $C_-$. Errors here are propagated input errors only.

| Top used for $C_+$ | Listed $t$ (GeV) | $C_+$ (MeV) | $\Delta_+$ (MeV) | $t_*-t$ (GeV) |
|---|---:|---:|---:|---:|
| Direct, Q007TP | 172.60 ± 0.27 | 1352.022 ± 5.813 | −13.778 ± 6.439 | 0.666 ± 0.372 |
| Pole from cross sections, Q007TP4 | 172.1 ± 0.6 | 1341.853 ± 12.330 | −23.947 ± 12.637 | 1.166 ± 0.652 |
| Running MS-bar $m_t(m_t)$ from cross sections, Q007TP2 | $162.5^{+2.1}_{-1.5}$ | $1152.046^{+40.400}_{-28.882}$ | $-213.754^{+40.494}_{-29.014}$ | $10.766^{+1.522}_{-2.116}$ |

### Edition selection

The [extractor](scripts/extract_db.py) preserves the PDG display strings and
confidence levels. The [supplement](data/koide_supplement.yaml) uses the
summary rows of the same `pdgall` release. The predictions page uses
`value_text` for Q003M or Q123SM, Q004M, Q005M, Q007TP and Q005A00.
For instance, the direct top's stored fit value 172.6035596 GeV differs from
the printed 172.60. The 2007 top's numeric field also disagrees with its printed
172.5. The 2008 and 2010 `mass_width` files carry a 1S bottom value.
The pre-existing tuple plots keep their original source precedence. See the
[edition conventions](data/quark_mass_conventions.yaml) for changes of scale
and the 1992 potential-model masses.

Of 31 editions from 1992 through 2026 with $s,c,b$, 29 have a direct top
point. The 1994 lower limit is excluded. Running comparisons start with the
[2012 MS-bar entry](https://pdg.lbl.gov/2012/tables/rpp2012-sum-quarks.pdf#page=2).
Earlier Q007TP2 rows do not establish that convention. Pole comparisons
begin in 2014. Top errors printed in two parts, as in
[2011](https://pdg.lbl.gov/2011/tables/rpp2011-sum-quarks.pdf#page=2),
are combined in quadrature. No missing value is carried between editions.

## Common QCD ratios and full SM inputs

**QCD.** Normalize $s=1$ and use the printed $c/s$ and $b/s$ ratios.
In 2016–18, before Q005A00, use $(b/c)(c/s)$ with a single shared $c/s$.
In 2026 [Q004MSR](https://pdg.lbl.gov/2026/listings/rpp2026-list-c-quark.pdf#page=5)
gives $11.761\pm0.047$ at 90% and
[Q005A00](https://pdg.lbl.gov/2026/listings/rpp2026-list-b-quark.pdf#page=5)
gives $53.88\pm0.12$. The result is $C_-/s=15.4524$ versus
$(c+s)/s=12.7610$, hence $\Delta_-/s=2.6914\pm0.0306$ under independence.
Even the largest linearized σ from these margins is 0.0394.
The formal prediction is $t_*/s=2123.83\pm3.52$.
These four-flavour inputs contain no same-theory $t/s$ for $C_+$.

The [2018 lattice matrix, Table IV](https://arxiv.org/pdf/1802.04248#page=29)
gives $B=b/c=4.578(8)$ and $S=s/c=0.08487(18)$ with
$\rho=0.45502225$. Transform once to $c/s=1/S$ and $b/s=B/S$.
This gives $\Delta_-/s=2.6752\pm0.0200$. The lattice matrix belongs to that
calculation alone. Its ratios follow the electromagnetic subtraction in
[Eqs. (5.6)–(5.8)](https://arxiv.org/pdf/1802.04248#page=21).

**Full SM.** The six-quark row at $\mu=M_Z$ in
[Huang and Zhou, Table 2](https://arxiv.org/pdf/2009.04851#page=10) uses
$m_f=y_f(246\ \mathrm{GeV})/\sqrt2$. With $(s,c,b,t)=(53.16,620,2839,168260)$
MeV and the [Table 8 correlations](https://arxiv.org/pdf/2009.04851#page=20),
$C_-=819.17\pm49.10$ and $C_+=2142.75\pm29.67$ MeV versus $c+s=673.16\pm17.94$
MeV. The same algebra gives $112.16\pm2.67$ GeV against
$t(M_Z)=168.26\pm0.75$ GeV. Matching uses a measured top in Eq. (5),
so this is a consistency check. Both fixed comparisons have their own
[inputs and matrices](data/koide_benchmarks.yaml).

## Shared errors and missing covariances

For $r=\sqrt{3(a^2+4az+z^2)}$, $\partial_a x=2-3(a+2z)/r$
and $\partial_z x=2-3(z+2a)/r$. Chain these derivatives through the
signed roots, squares and differences. With $J$ the Jacobian with respect
to the **primitive** inputs, propagate $J\Sigma J^{\mathsf T}$.
For example $\partial_s\Delta_-=\partial_s C_--1$ and
$\partial_b\sqrt{t_*}=2/\sqrt b+2(\partial_b C_-)/\sqrt{C_-}$.
Even for diagonal $\Sigma$, in the 2026 direct comparison
$\mathrm{Cov}(C_-,C_+)=-0.5404$ and
$\mathrm{Cov}(\Delta_-,\Delta_+)=5.1044$ MeV². The residual correlation
is 0.155. Subtracting residuals cancels the shared $c+s$ exactly.

| Input block | Unavailable in the adopted sources | Treatment |
|---|---|---|
| Final mass evaluations | $\Sigma_{sc},\Sigma_{sb},\Sigma_{cb}$ | Independent reference and sharp marginal bounds |
| Each top extraction | $\Sigma_{ts},\Sigma_{tc},\Sigma_{tb}$, plus direct–pole, direct–running and pole–running | One top at a time, no combined pull |
| PDG ratio evaluations | Covariance of $c/s$ with $b/s$ or with $b/c$ | Keep algebraic sharing and vary the residual correlation |
| Lattice and full SM benchmarks | Cross-covariance with the PDG rows and between scales | Use each published submatrix internally |
| Successive editions | Joint uncertainties across reused inputs and changed conventions | No fit treating editions as independent |

The [PDG review, p. 4](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-quark-masses.pdf#page=4)
explains the factor 1.645. Divide 90% half-widths by
$z_{0.95}=1.644853627$ before combining them with standard errors.
For unlabelled errors take the quoted width as a nominal σ.
Directional errors use the appropriate side of each asymmetric input
according to the sign of the derivative. The covariance, Gaussian 90%
display and correlation bounds instead use the larger side. For one
output let $a_i=|J_i|\sigma_i$. The possible σ runs from
$\max(0,2\max_i a_i-\sum_i a_i)$ to $\sum_i a_i$ by vector addition.
Different observables need not attain their extrema at the same matrix.

The **printed input ranges** view varies each input within its displayed
endpoints, retaining shared variables. In 2026 this gives
$172.7085\le t_*\le173.8241$ GeV. Such boxes have no assigned joint coverage.
For pure ranges through 2005 only the box and an illustrative midpoint
are shown. At $u=\sqrt{b/s}$ the signed branch requires $u\ge 2+\sqrt3$.
The 1994, 1996 and 1997 boxes cross this boundary. Restrict to the real
part for $C_-$ and $t_*$. On it $C_-,C_--s,t_*$ increase in $s$ at fixed
$b$. At fixed $s$ the possible interior extrema in $b$ occur at
$u=2+2\sqrt3$ for $C_-$ and $u=2+3/\sqrt2$ for $t_*$.
Include the boundary intersections as well as the corners. The upper
completion increases in $t$ and decreases in $b$ throughout the printed boxes.

## Reproduction

To inspect all editions in Node with the same calculation as the browser,
run the following from the repository root. Masses in the returned objects
are in MeV. Change `direct` to `pole` or `running` to switch the comparison.

```js
const chain = require("./docs/koide-chain.js")
const { listed } = chain.history(require("./docs/data.json"))
console.table(listed.map(({ direct: { year, results: r } }) => ({
  year, Cminus: r.minus.v, Cplus: r.plus?.v, sum: r.sum.v,
  deltaMinus: r.dm.v, deltaPlus: r.dp?.v, topStar: r.star.v, top: r.top?.v
})))
```

Run `node tests/koide_chain.js` from the repository root with the committed
site data. The test substitutes both solutions into $K$, removes the top
and charm inputs, checks the analytic gradients against finite differences
and exercises the three top choices and four uncertainty displays.
`python3 -m pytest -q tests/test_koide_chain.py` also checks the YAML inputs
against the site payload. For a new release run the [normal build](README.md#updating-each-year).
