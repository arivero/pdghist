# pdghist

**The history of PDG values for the fundamental parameters of the Standard Model.**

The [Particle Data Group](https://pdg.lbl.gov/) (PDG) publishes the *Review of
Particle Physics* every year, with the world's best estimate for each particle
mass, width and mixing parameter. Those estimates *change* as new measurements
come in. `pdghist` plots that history: for every quantity, **x = PDG edition
year**, **y = the value with its error bars**.

🌐 **Live site:** https://arivero.github.io/pdghist/
*(served from the [`docs/`](docs/) folder via GitHub Pages — see repo Settings → Pages)*

Each plot overlays the **independent PDG sources** that carry the quantity, as a
sanity cross-check:

| series | source |
|---|---|
| **PDG database** | the all-editions `pdgall` SQLite database (headline value per edition, back to 1958) |
| **mass_width file** | the yearly `mass_width` machine-readable files (2004–present) |
| **Electroweak review** | scheme and fit values extracted from the PDG *Electroweak Model* review. The direct effective leptonic angle is also in the database as S044SEF |
| **EW fit (constrained)** | the SM-constrained best-fit `m_W` and `m_Z` from the EW review's fit table (~2× more precise than direct `m_W`) |

## The site

- **All masses together** — one high-resolution figure at the top with every
  Standard Model mass on a single logarithmic axis; the line is the PDG value
  and the shaded band is its uncertainty.
- **Per-quantity plots** — one card per quantity, grouped by category.
- **[Koide predictions](https://arivero.github.io/pdghist/predictions.html#koide-chain)** —
  reconstruct $C_-$ and $C_+$ by edition and compare each with $c+s$.
  Predict the top from $s,b$ alone, then select a direct, pole or running
  measurement. The [calculation note](koide-chain.md) gives the dates, branches,
  90% intervals, missing covariances and separate QCD and full SM comparisons.
- **Vertical zoom** — modern error bars are tiny next to the huge 1980s ones,
  so on the full-range axis they collapse to nothing. Append `?recent=N` to the
  URL (or use the zoom bar) to show only the last `N` editions of every plot;
  the y-axis rescales and the shrinking error bars become visible. It is a URL
  parameter on purpose — the state survives bookmarking and **printing**.
  Examples: `?recent=10`, `?recent=5`.
- **Reference lines** — selected plots show horizontal dashed lines for
  notable theoretical predictions (e.g. the de Vries numerological prediction
  `sin²θ_W = 0.22310132` on the on-shell weak mixing angle plot). Toggle them
  on/off with the "Show reference lines" checkbox; the preference is saved in
  `localStorage`. Defined in the `ANNOTATIONS` map in `docs/app.js`.

## What's tracked

Fundamental Standard Model parameters only — quark masses, lepton masses,
W/Z/Higgs masses and widths, the weak mixing angle (on-shell and effective),
and the neutrino mixing angles and mass-squared differences. The full
catalogue, with PDG Identifiers, is in [`data/quantities.yaml`](data/quantities.yaml).

## Repository layout

```
data/
  quantities.yaml      catalogue of tracked quantities + their PDG Identifiers
  history_covariance.yaml  edition inputs, covariance modes and W-Z covariance for the history diagnostics
  decay_inputs/        2025 and 2026 decay and mass-response inputs, their diff and later updates
  quark_mass_conventions.yaml  scale and scheme of the d, s, b masses in each edition, quoted from its quark Summary Table
  koide_supplement.yaml  printed running and pole tops, c/s and b/c from pdgall
  koide_benchmarks.yaml  fixed lattice QCD and full SM inputs and correlations
  <year>/
    summary.yaml       SM parameter values for that PDG edition  (from the database)
    masses.yaml        particle masses/widths parsed from that year's mass_width file
    electroweak.yaml   weak mixing angle, extracted from the Electroweak review
    src/
      mass_width.<ext>        the raw mass_width file as downloaded from pdg.lbl.gov
      electroweak_review.md   the sin^2(theta_W) values extracted from the review PDF
  _sqlite/             the pdgall SQLite database — git-ignored (binary, 60+ MB)
scripts/
  fetch.sh             download all raw PDG sources
  parse.py             mass_width files  -> data/<year>/masses.yaml
  extract_db.py        pdgall SQLite     -> data/<year>/summary.yaml + quantities.yaml + koide_supplement.yaml
  scrape_reviews.py    Electroweak review PDFs -> data/<year>/electroweak.yaml
  build_site.py        all YAML          -> docs/data.json
  joint_electroweak.py   W and leptonic angle with their shared inputs
  pole_covariance.py   W/Z pole-angle comparison for 2025 and 2026
  lepton_weak_ratio.py lepton/electroweak ratios by edition and W-mass inversions
  decay_inputs.py      frozen baryon, meson and lepton inputs and B-violating limits by edition
tests/                 pytest checks of the diagnostics + a node render smoke test
docs/                  the GitHub Pages site, including predictions.html and koide-chain.js
```

**On sources and traceability.** Every raw *text* source is committed
(`data/<year>/src/`). Two kinds of source are deliberately **not** committed:

- the PDG SQLite database is binary and large — instead, the YAML it produces
  (`summary.yaml`, `quantities.yaml`) is the traceable, diff-able source kept in
  the repo;
- the Electroweak review **PDFs are copyrighted** — they are downloaded, parsed,
  and discarded. Only the extracted numeric values (facts, not copyrightable)
  and a short quoted excerpt are kept, as markdown, in
  `data/<year>/src/electroweak_review.md`.

`scripts/fetch.sh` and `scripts/scrape_reviews.py` record exactly where every
source came from.

## Building locally

```sh
pip install -r requirements.txt
sudo apt-get install poppler-utils      # provides pdftotext, used by scrape_reviews.py
./scripts/fetch.sh                       # download raw PDG sources
python3 scripts/parse.py                 # mass_width files -> masses.yaml
python3 scripts/extract_db.py            # SQLite database  -> summary.yaml
python3 scripts/scrape_reviews.py        # Electroweak review PDFs -> electroweak.yaml
python3 scripts/build_site.py            # everything       -> docs/data.json
python3 -m http.server -d docs 8000      # preview at http://localhost:8000
```

## Updating each year

**Keep this repository alive — the PDG publishes a new edition every year, and
`pdghist` is only interesting if it keeps up.** When the new edition appears
(typically mid-year for the `mass_width` file, late in the year for the
database), do this:

1. **Add the new `mass_width` file.** Edit `scripts/fetch.sh` and extend the
   year range so the new year is included (e.g. `seq 2010 2027`). Check the
   exact filename/extension on `https://pdg.lbl.gov/<year>/mcdata/`.
2. **Point at the new database.** On `https://pdg.lbl.gov/<year>/api/` find the
   new `pdgall-<year>-vX.Y.Z.sqlite` file and update `SQLITE_URL` in
   `scripts/fetch.sh`. (`extract_db.py` automatically picks the newest
   `pdgall-*.sqlite` in `data/_sqlite/`.)
3. **Add the new Electroweak review.** Add the new year to the `YEARS` list in
   `scripts/scrape_reviews.py` (only editions with a `rev-standard-model.pdf`,
   i.e. 2008 onward).
4. **Re-run the pipeline:**
   ```sh
   ./scripts/fetch.sh
   python3 scripts/parse.py
   python3 scripts/extract_db.py
   python3 scripts/scrape_reviews.py
   python3 scripts/build_site.py
   ```
   This creates the new `data/<year>/` directory and refreshes every
   `summary.yaml` (older editions can change too — the PDG sometimes revises
   past values in the database).
5. **Review the diff.** `git diff data/` should show the new year plus any
   genuine revisions. If a value looks wildly off compared to neighbouring
   years, cross-check it against the live data on https://pdg.lbl.gov/ before
   committing — the overlaid source series exist precisely to catch this.
6. **Commit** the new/changed YAML, the new `src/` files, and `docs/data.json`
   (see below).

If a brand-new quantity should be tracked, add it to the `QUANTITIES` list in
`scripts/extract_db.py` (you need its PDG Identifier — find it via
[pdgLive](https://pdglive.lbl.gov/)). PDG occasionally *renames* Identifiers;
when that happens, an entry's `pdgid` can be a list (current id first, legacy
id second) and the editions are merged automatically.

## Committing changes

This repo has no automated deploy — committing the regenerated files *is* the
update. After re-running the pipeline:

```sh
# review what changed first
git status
git diff --stat data/ docs/data.json

# stage the regenerated data, sources, and site payload
git add data/ docs/data.json
git add scripts/ docs/*.html docs/*.js docs/*.css   # only if you changed code

git commit -m "Update to PDG <year> edition"
git push
```

Notes:
- **Never** `git add data/_sqlite/` — the binary database is git-ignored on
  purpose. Never commit a review PDF either; only the extracted markdown.
- `docs/data.json` is a build artefact but **is** committed, because GitHub
  Pages serves the site straight from `docs/` with no build step.
- Keep one commit per PDG edition update so the history is easy to bisect.

## First-row CKM history

[Early record and the 2005 kaon update](ckm-early.md) · [Early data](data/ckm_early.yaml) · [2008–2026](ckm-first-row.md) · [Later data](data/ckm_first_row.csv) · [Issue 7](https://github.com/arivero/pdghist/issues/7)

The archive separates early parameter fits, bounds and point determinations. The [early replay](scripts/ckm_early.py) starts complete point sums in 1990. In 2005 the neutral-kaon rate changed while the general CKM review still gave its 2004 inputs. In 2007 the specialist review revised the nuclear result. A comparison of nine transitions separates the effects of decay data, total corrections and averaging.

The largest change in 2008–2026 came in 2020. Updating the inner electroweak correction at a fixed nuclear input reproduces both displayed Vud values. A shift in the relative contribution of the kaon channels partly compensated the fall. The data preserve the direct test and the unitarity-constrained fit separately.

## Joint W mass and angle comparison

[Conditional angle test](joint-electroweak.md) · [Code](scripts/joint_electroweak.py) · [Issue 6](https://github.com/arivero/pdghist/issues/6)

The 2026 direct angle adds little discrimination at the registered W mass in the independent-input calculation. The conditional pulls are +0.331 for the de Vries hypothesis and −0.319 for the SM. The full PDG joint covariance is unavailable. The calculation reports alternative correlations and the precision a new measurement would need. Over a [common family of calibration and theory correlations](joint-electroweak.md#5-can-the-missing-correlations-reverse-the-w-comparison), the angle can add at most 0.04870 to twice the log likelihood ratio for de Vries against the SM. The W pole alone contributes −0.98208.

## W/Z pole comparison in two editions

Run `python3 scripts/pole_covariance.py` to reproduce the comparison from the display strings in the 2025 and 2026 summary files. Both W listings use a mass-dependent-width Breit–Wigner parameter. Convert each mass with $\bar M=M/\sqrt{1+(\Gamma/M)^2}$ and compute $S=1-(\bar M_W/\bar M_Z)^2$. The direct and fitted on-shell histories on the site use their own conventions.

| Edition | $S$ | Independent-input standard error | Standard error over all input correlations |
|---|---:|---:|---:|
| 2025 | 0.22317850 | 0.00026081 | 0.00019640–0.00031818 |
| 2026 | 0.22330640 | 0.00015495 | 0.00008806–0.00020983 |

For the four marginal uncertainties let $u_i=|\partial_i S|\sigma_i$. In the linear approximation a correlation matrix is a Gram matrix of unit vectors, so the possible standard errors are the lengths of sums of four vectors of lengths $u_i$. Their maximum is $\sum u_i$ and their minimum is $\max(0,2\max u_i-\sum u_i)$. For the 2026 edition the offset from the de Vries value $0.22310132$ spans 0.98–2.33 standard errors on those assumptions. A statistic for the change *between* editions additionally needs their shared covariance.

The 2025 W record contains numeric $80.377\pm0.012$ GeV and display text $80.3692\pm0.0133$ GeV. The display agrees with the printed world average; the yearly mass-width file rounds it to 80.369 GeV. The script uses the same display convention for all four inputs and preserves the underlying source records. [2025 listing](https://pdg.lbl.gov/2025/listings/rpp2025-list-w-boson.pdf#page=1) · [2026 listing](https://pdg.lbl.gov/2026/listings/rpp2026-list-w-boson.pdf#page=1) · [Calculation](https://github.com/arivero/pdghist/issues/3#issuecomment-7192852130)

## Two lepton–electroweak equalities imply different W masses

Define $A_\ell=(m_e+m_\mu+m_\tau)/6$, $B=\sqrt{M_Z^2-M_W^2}$ and
$v_F=(\sqrt{2}G_F)^{-1/2}$. The 2026 inputs give $A_\ell=313.84990$ MeV,
$B=43.09410$ GeV and $v_F=246.219672(63)$ GeV. The proposed comparisons
$m_\tau\simeq\alpha(0)v_F$ and $A_\ell\simeq\alpha(0) B$ can be tested
together through the quotient of their normalized sides.

$$R=\frac{m_\tau/(\alpha v_F)}{A_\ell/(\alpha B)}
    =\frac{6m_\tau}{m_e+m_\mu+m_\tau}\frac{B}{v_F}.$$

The explicit $\alpha$ cancels. In 2026 the two factors
$m_\tau/(\alpha v_F)=0.98896801$ and $\alpha B/A_\ell=1.00198492$
give $R=0.99093103$. Exact $R=1$ allows both original comparisons to
share a common multiplicative offset. Exact $A_\ell=\alpha B$ fixes one
of them separately. Neither test assumes the Koide sum rule.
[PDG physical constants](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-phys-constants.pdf) ·
[PDG tau listing](https://pdg.lbl.gov/2026/listings/rpp2026-list-tau.pdf) ·
[2026 edition records](data/2026/summary.yaml)

| Ratio and W/Z mass convention, 2026 | Value | Independent standard error | Sharp standard-error range | Smallest $\lvert1-\mathrm{ratio}\rvert/\sigma$ |
|---|---:|---:|---:|---:|
| $R$, listed Breit–Wigner masses | 0.99093103 | 0.00034423 | 0.00022978–0.00043058 | 21.06 |
| $R$, converted pole masses | 0.99049165 | 0.00034909 | 0.00016979–0.00049087 | 19.37 |
| $\alpha(0) B/A_\ell$, listed | 1.00198492 | 0.00035134 | 0.00018757–0.00048015 | 4.13 |
| $\alpha(0) B/A_\ell$, pole | 1.00154064 | 0.00035621 | 0.00012693–0.00054109 | 2.85 |

Each row uses the marginal errors on the three lepton masses, the two boson
masses and the relevant constant. Pole rows also propagate both listed widths
through the conversion above. The same tau measurement enters the numerator
and denominator of $R$, with log derivative
$(m_e+m_\mu)/(m_\tau\sum m_\ell)$. For signed derivatives times marginal
errors, the vector-length construction above gives the sharp first-order
range over all correlations. The reported distances measure precision for
these specified equalities. A global discovery probability would require a
model for how candidate relations were selected.
[W listing](https://pdg.lbl.gov/2026/listings/rpp2026-list-w-boson.pdf) ·
[Z listing](https://pdg.lbl.gov/2026/listings/rpp2026-list-z-boson.pdf)

**Inverting the equalities.** With listed masses set
$M_W^*=\sqrt{M_Z^2-B_*^2}$. The two choices of $B_*$ place $M_W^*$ on
opposite sides of the measured $80.3625(77)$ GeV.

| Equality | $B_*$ | 2026 implied $M_W^*$ (GeV) | Measured minus implied (MeV) | Residual standard error (MeV), independent [min, max] |
|---|---|---:|---:|---:|
| $R=1$ | $v_F A_\ell/m_\tau$ | 80.149757 | +212.743 | 8.029 [5.351, 10.049] |
| $A_\ell=\alpha(0) B$ | $A_\ell/\alpha(0)$ | 80.408220 | −45.720 | 8.102 [4.332, 11.068] |

The second row reproduces the $5.6$ independent-error discrepancy in §5.4
of *Testing the Pion-Normalized Inverse Down-Quark Koide Relation*. Using
the 2026 $M_Z=91.1879(20)$ GeV throughout gives $5.64$. The manuscript
used $91.1880(20)$ GeV, the 2024–2025 display value. The extremal correlations
give a range of 4.13–10.55 standard errors for this W residual. The first
row gives 21.17–39.76. These are linear propagated distances. The CMS
measurement below also enters the 2026 world average.
[2025 records](data/2025/summary.yaml) · [2026 records](data/2026/summary.yaml)

**Later measurement check.** Freezing *all* non-W inputs at their 2023
values gives $M_W^*=80.149366$ GeV for $R=1$ and $80.408735$ GeV for
$A_\ell=\alpha B$. CMS subsequently announced $80.3602(99)$ GeV in
September 2024. The observed-minus-implied residuals are +210.834 and
−48.535 MeV, respectively. Their largest allowed first-order standard errors
are 12.385 and 13.747 MeV, giving minimum distances of 17.02 and 3.53.
This retrospective check holds out the W measurement. The choice of
hypotheses was made with later data available.
[2023 constants](https://pdg.lbl.gov/2023/reviews/rpp2023-rev-phys-constants.pdf) ·
[2023 records](data/2023/summary.yaml) · [CMS measurement](https://doi.org/10.1038/s41586-026-10168-5)

Run `python3 scripts/lepton_weak_ratio.py` for all 33 editions with the five
printed masses (1988–2026), at fixed 2026 $G_F$ and $\alpha(0)$. Before 2007
the tau errors are asymmetric, so the script reports central values only.
In listed masses $R$ runs from 1.02259 in 1988 to 0.98852 in 2000, then
0.99065 in 2024–2025 and 0.99093 in 2026. $\alpha B/A_\ell$ was 0.99949
in 2000 and 1.00170 in 2024–2025. Successive editions reuse measurements.
The sequence describes changes in estimates at fixed definitions, and a combined
significance would require their joint covariance. Testing scale dependence
requires a matched definition of the running lepton and electroweak
parameters, including electroweak thresholds.

## What the pion decay width implies for the inverse mass test

The 2016–2026 pion reviews keep $f_{\pi^+}|V_{ud}|=127.13$ MeV. A revision
of the nuclear beta-decay input moved the inferred $f_{\pi^+}$ from 130.50 to
130.56 MeV. The inverse down-quark Koide and lepton-trace hypotheses with
$C_\pi=1/2$ instead give 129.9584 MeV from the lattice ratio $m_b/m_s$.
The measured product then requires $|V_{ud}|=0.9782362$, exceeding the pion
review's nuclear input by 0.0045062. Its independent-input error is 0.0011723,
and arbitrary correlations permit an error as large as 0.0018790. The
lattice analysis's published scale sensitivity implies that a 0.06 MeV
change in its old calibration moves the model result by about 0.013 MeV.

With the PDG neutron decay formula and PERKEO III axial coupling, the same
hypotheses imply a neutron lifetime of 870.402 s, compared with the
UCNτ result of 877.83 s. Run `python3 scripts/pion_decay_vud.py` to reproduce
the six editions, the shared-scale response and the neutron comparison.
[Calculation and primary sources](data/2026/src/pion_decay_calibration.md) ·
[Machine-readable inputs](data/pion_decay_calibration.yaml)

## Neutral-pion two-photon width

The 2005 cubic rescaling of the total Z width gives 8.0933 eV with the 2026 listings. PrimEx I and II measured the neutral-pion two-photon partial width as 7.802 ± 0.117 eV. The difference is 2.48 combined standard errors under the stated independence assumptions. [Inputs, normalization and calculation](data/2026/src/neutral_pion_width.md)

## Frozen inputs for baryon-pole and mass-response tests

`data/decay_inputs/2026.yaml` and `2025.yaml` freeze, for each edition, the masses and mean lives of $p$, $n$, $\Lambda$, $\Sigma^0$, $\pi^\pm$, $\pi^0$, $K^\pm$, $B^\pm$ and the three charged leptons, together with the baryon-number-violating limits requested in [issue #5](https://github.com/arivero/pdghist/issues/5). Each edition is read from its own database release (`pdgall-2026.0.sqlite`, release of 30 May 2026; `pdgall-2025-v0.2.2.sqlite`, release of 26 November 2025). Every entry carries its PDG Identifier, the printed summary value, the value type of the selected row and, for limits, the confidence level, reference and target. Run `python3 scripts/decay_inputs.py` with the databases in `data/_sqlite/`, or `python3 scripts/decay_inputs.py --check` without them. The tests are in `tests/test_decay_inputs.py`.

All masses are physical masses of the listed charge state. Isospin-averaged pure-QCD lattice masses are a different observable and are not stored. Widths use one convention, $\Gamma=\hbar/\tau$ with $\hbar=6.582119569\times10^{-25}$ GeV s and the Julian year $3.15576\times10^7$ s. The three kinds of bound are kept apart.

| Kind | Example (2026) | Partial width bound |
|---|---|---|
| Lower limit on a partial lifetime | $p\to e^+\pi^0$: $\tau/B>2.4\times10^{34}$ yr, 90% CL, S016T06 | $8.69\times10^{-67}$ GeV |
| Upper limit on a branching fraction | $\Lambda\to\pi^-e^+$: $B<4\times10^{-7}$, 90% CL, S018R09 | $1.01\times10^{-21}$ GeV |
| Total-width budget | free $n$: $\tau_n=878.3\pm0.4$ s, S017T | $7.49\times10^{-28}$ GeV |

All neutron limits concern neutrons bound in nuclei. The $N\to\nu\pi$ rows do not resolve the lepton number of the invisible neutrino. The neutron rows $e^+K^-$ (S016T08, $1.7\times10^{31}$ yr) and $e^-K^+$ (S016T40, $3.2\times10^{31}$ yr) are separate entries, and a test checks their orientation and the charge balance of every mode. No $\Sigma^0$ limit and no $\Lambda\to\pi^0\nu$ limit exist in the listings, so the total width is recorded as the only bound. Between the 2025 and 2026 editions the limits are unchanged; the neutron mean life ($878.4\pm0.5\to878.3\pm0.4$ s), the $B^\pm$ mean life ($1.638\to1.637$ ps) and the proton, neutron and electron masses (CODATA 2022) change ([diff](data/decay_inputs/diff_2025_2026.yaml)). [`updates.yaml`](data/decay_inputs/updates.yaml) keeps the later Super-Kamiokande result [arXiv:2510.26232v2](https://arxiv.org/abs/2510.26232) as a separate version: $p\to\nu\pi^+$ weakens to $3.5\times10^{32}$ yr and $n\to\nu\pi^0$ strengthens to $1.4\times10^{33}$ yr (abstract and Table IV).

Status: a compilation of published values with derived widths. It contains no new result.

## Edition-to-edition changes and their covariance

Successive PDG averages reuse measurements, so the change between two editions
needs a covariance. `scripts/build_site.py` classifies every adjacent pair of
editions of the W and Z mass histories (database and EW-fit series) with the
records in [`data/history_covariance.yaml`](data/history_covariance.yaml) and
shows the decision in each card ("Edition-to-edition changes…") and in the
point tooltips.

- **Known covariance** $c$: $\mathrm{Var}(\Delta)=v_1+v_2-2c$.
- **Certified nested average.** If both editions are inverse-variance averages
  of independent Gaussian inputs with fixed errors, the earlier input set is
  contained in the later one, and the builder reproduces both published values
  from the listed inputs, then $\mathrm{Cov}(\hat\theta_1,\hat\theta_2)=v_2$ and
  $Z=\Delta/\sqrt{v_1-v_2}\sim N(0,1)$ exactly. Innovations along one nested
  chain are independent, and only such a chain is combined into a $\chi^2$.
- **Unknown covariance** (every pair without a record): the change is shown
  with $\sigma(\Delta)\in[|\sigma_1-\sigma_2|,\sigma_1+\sigma_2]$ and the
  corresponding range of $|\Delta|/\sigma(\Delta)$. A growing error and a
  changed mean with unchanged error are flagged as outside the nested model.

Two formats of one PDG average (database row, `mass_width` file, review table)
count as one observation; the diagnostic pairs editions within one series.

**Results from the 2022–2026 listings** (PDG W and Z listings, page 1, read on
2026-11-26; values and short quotes in the YAML file):

| Series | Pair | Decision | Statistic |
|---|---|---|---|
| Z mass | 2022→2023 | same input (LEP-SLC 06) | no innovation |
| Z mass | 2023→2024 | nested: LEP + CDF 22, "assuming no correlations" | $Z=+0.635$ |
| Z mass | 2024→2025 | same inputs | no innovation |
| Z mass | 2025→2026 | nested: + LHCb 25AH | $Z=-0.243$ |
| Z mass | chain 2022–2026 | one nested chain | $\chi^2_2=0.462$, $p=0.794$ |
| W mass | 2023→2024 | AMOROSO 24 recombination, CDF-II removed: not nested, error grows | $|\Delta|/\sigma\in[0.31,6.0]$ |
| W mass | 2025→2026 | new LHC-TeV combination with CMS, ATLAS update: not nested | $\Delta=-6.7$ MeV, $|\Delta|/\sigma\in[0.32,1.20]$ |
| EW fit $M_W$, $M_Z$ | all pairs | global fits with changing inputs | unknown-covariance ranges |

The builder reproduces the 2024 and 2026 database values of $M_Z$
(91.18797809… and 91.18787330… GeV) from the listed inputs to $10^{-14}$, and
each nested $Z$ equals the pull of the added measurement against the previous
average. The Z innovation therefore follows from the listing, through the YAML
record and `build_site.py`, to the table in the Z-mass card.

**Weak-angle series.** `derived_swsq` now takes the within-edition W–Z
covariance,
$\sigma_q^2=4r^4[\sigma_W^2/M_W^2+\sigma_Z^2/M_Z^2-2\,\mathrm{Cov}(M_W,M_Z)/(M_WM_Z)]$,
for both `derived_direct` and `derived_fit`. A common fractional scale error on
both masses cancels from the ratio. PDG prints no W–Z covariance, so each point
carries the declared $\rho$, a dashed envelope bar over the allowed
correlations, and the input source. For the fit series the review's printed
$s^2_W$ uncertainty, widened by half a unit in each last digit, restricts
$\rho$ to $[0.012,0.769]$ (2018), $[0.471,1]$ (2025) and $[-0.085,0.757]$
(2026); this assumes that the printed $s^2_W$ error is the same fit's
propagation. In 2018 and 2025 the declared $\rho=0$ lies outside that interval,
and the plotted error uses the nearest compatible $\rho$.

**Format checks recorded on the points.** The 2022 `mass_width` file prints
$M_W=80.379$ GeV while the listing and the database display give
$80.377\pm0.012$ GeV; the 2024 and 2025 database numeric columns keep
$80.377\pm0.012$ GeV while the display text and the listing give
$80.3692\pm0.0133$ GeV. The diagnostics use the display text in those cases.

Tests: `pip install pytest` and `python3 -m pytest -q tests` (the site smoke
test also needs `node`). They cover the two-measurement example
($Z=\sqrt2$ against the independent-release value $\sqrt{2/3}$), three nested
releases with zero cross-innovation covariance, an identical release, a changed
mean with unchanged variance, the common-scale cancellation, the real Z chain,
and a render of every card with and without the diagnostic fields.

## Known gaps / future work

- **The weak mixing angle** is taken from the *Electroweak Model* review, which
  only exists as a PDF from the 2008 edition onward — so `sin^2(theta_W)`
  history starts at 2008, not 1958.
- **CKM matrix elements and α_s(M_Z)** are likewise not in the machine-readable
  database; they could be added with the same review-scraping approach used for
  the weak mixing angle (`scripts/scrape_reviews.py`).

## License & attribution

Code: [MIT](LICENSE). Data: derived from the PDG *Review of Particle Physics*,
CC BY 4.0 — cite S. Navas *et al.* (Particle Data Group),
Phys. Rev. D **110**, 030001 (2024) and yearly updates.
