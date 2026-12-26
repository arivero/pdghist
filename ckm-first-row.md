# What moved the direct CKM first-row test?

[PDG records, 2008–2026](data/ckm_first_row.csv) · [Calculation](scripts/ckm_first_row.py) · [Tests](tests/test_ckm_first_row.py) · [Issue 7](https://github.com/arivero/pdghist/issues/7)

**The largest change in these 19 editions comes in 2020.** The direct sum $S=|V_{ud}|^2+|V_{us}|^2+|V_{ub}|^2$ fell from 0.9994(5) to 0.9985(5). Replaying the change in one electroweak correction at a fixed nuclear input reproduces both displayed values of $|V_{ud}|$. The kaon average partly compensated that fall even though neither displayed kaon channel increased.

## The edition record

Each edition links to the PDF page giving the first-row test in the CKM review by A. Ceccucci, Z. Ligeti and Y. Sakai. Parentheses give errors on the last digits. The [CSV](data/ckm_first_row.csv) gives each input page and equation. The separate `fit_*` columns preserve the global fit including its asymmetric errors. That fit imposes three-generation unitarity, so its first row cannot test that assumption. In 2026, for instance, [the same page](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-ckm-matrix.pdf#page=12) gives the direct test before the constrained matrix in Eq. (12.27).

| Editions | Vud magnitude | Vus magnitude | 1000 × Vub magnitude | Published $S$ | Replay from displayed inputs |
|---|---:|---:|---:|---:|---:|
| [2008](https://pdg.lbl.gov/2008/reviews/rpp2008-rev-ckm-matrix.pdf#page=13) · [2009](https://pdg.lbl.gov/2009/reviews/rpp2009-rev-ckm-matrix.pdf#page=13) | 0.97418(27) | 0.2255(19) | 3.93(36) | 0.9999(11) | 0.9998923673 |
| [2010](https://pdg.lbl.gov/2010/reviews/rpp2010-rev-ckm-matrix.pdf#page=13) · [2011](https://pdg.lbl.gov/2011/reviews/rpp2011-rev-ckm-matrix.pdf#page=13) | 0.97425(22) | 0.2252(9) | 3.89(44) | 0.9999(6) | 0.9998932346 |
| [2012](https://pdg.lbl.gov/2012/reviews/rpp2012-rev-ckm-matrix.pdf#page=13) · [2013](https://pdg.lbl.gov/2013/reviews/rpp2013-rev-ckm-matrix.pdf#page=13) | 0.97425(22) | 0.2252(9) | 4.15(49) | 0.9999(6) | 0.9998953250 |
| [2014](https://pdg.lbl.gov/2014/reviews/rpp2014-rev-ckm-matrix.pdf#page=14) · [2015](https://pdg.lbl.gov/2015/reviews/rpp2015-rev-ckm-matrix.pdf#page=14) | 0.97425(22) | 0.2253(8) | 4.13(49) | 0.9999(6) | 0.9999402094 |
| [2016](https://pdg.lbl.gov/2016/reviews/rpp2016-rev-ckm-matrix.pdf#page=14) · [2017](https://pdg.lbl.gov/2017/reviews/rpp2017-rev-ckm-matrix.pdf#page=14) | 0.97417(21) | 0.2248(6) | 4.09(39) | 0.9996(5) | 0.9995589570 |
| [2018](https://pdg.lbl.gov/2018/reviews/rpp2018-rev-ckm-matrix.pdf#page=14) · [2019](https://pdg.lbl.gov/2019/reviews/rpp2019-rev-ckm-matrix.pdf#page=12) | 0.97420(21) | 0.2243(5) | 3.94(36) | 0.9994(5) | 0.9993916536 |
| [2020](https://pdg.lbl.gov/2020/reviews/rpp2020-rev-ckm-matrix.pdf#page=12) · [2021](https://pdg.lbl.gov/2021/reviews/rpp2021-rev-ckm-matrix.pdf#page=12) | 0.97370(14) | 0.2245(8) | 3.82(24) | 0.9985(5) | 0.9985065324 |
| [2022](https://pdg.lbl.gov/2022/reviews/rpp2022-rev-ckm-matrix.pdf#page=12) · [2023](https://pdg.lbl.gov/2023/reviews/rpp2023-rev-ckm-matrix.pdf#page=12) | 0.97373(31) | 0.2243(8) | 3.82(20) | 0.9985(7) | 0.9984751953 |
| [2024](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-ckm-matrix.pdf#page=12) · [2025](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-ckm-matrix.pdf#page=12) | 0.97367(32) | 0.22431(85) | 3.82(20) | 0.9984(7) | 0.9983628374 |
| [2026](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-ckm-matrix.pdf#page=12) | 0.97367(32) | 0.22431(85) | 3.89(16) | 0.9984(7) | 0.9983633771 |

Every replay rounds to the printed sum. The extra digits expose the arithmetic of rounded inputs. They carry no additional experimental precision. Consecutive editions with the same direct values and review revision share a row. The 2019 edition even changes equation and page numbers while retaining the January 2018 revision. Treating those editions as independent would overcount evidence.

The direct entries are SM extractions from superallowed nuclear beta decays, kaon decays and $b\to u$ determinations. The [2008 review, p. 3](https://pdg.lbl.gov/2008/reviews/rpp2008-rev-ckm-matrix.pdf#page=3) uses semileptonic kaons in Eq. (11.8). From [2010, p. 3](https://pdg.lbl.gov/2010/reviews/rpp2010-rev-ckm-matrix.pdf#page=3) the selected value combines this channel with a leptonic kaon-to-pion ratio. The latter uses $|V_{ud}|$, so unconstrained by unitarity does not imply statistical independence.

## Separating the shifts

Use the difference of the two squared magnitudes for each entry, in millionths of unity. This additive decomposition is exact for displayed central values. In 2014–2018 the change came mainly from $|V_{us}|^2$ (−449.600). In 2018–2020 the three changes were **−973.950, +89.760 and −0.931**, for a net **−885.121**. Between 2024 and 2026 only the displayed $|V_{ub}|$ moved, by enough to change $S$ by +0.540 millionths.

**Nuclear normalization.** The [2020 CKM review, p. 3](https://pdg.lbl.gov/2020/reviews/rpp2020-rev-ckm-matrix.pdf#page=3) attributes the drop chiefly to a dispersion calculation of radiative corrections. The [2020 specialist review, Eq. (66.3)](https://pdg.lbl.gov/2020/reviews/rpp2020-rev-vud-vus.pdf#page=1) gives the numerator and both corrections. Hold the 2020 numerator fixed and change only the inner electroweak correction,

$$
 |V_{ud}|^2=\frac{0.97148(20)}{1+\Delta_R^V},\qquad
 \Delta_R^V=0.02361(38)\ \longrightarrow\ 0.02467(22).
$$

This retrospective substitution gives 0.97420347 and 0.97369944 for the magnitudes, and a shift of −981.796 millionths in their squares. The 7.846 millionths difference from the displayed shift fits the rounding of the two magnitudes. This demonstrates sufficiency at that resolution. It does not isolate a separate experimental shift. In [2022, pp. 2–3](https://pdg.lbl.gov/2022/reviews/rpp2022-rev-ckm-matrix.pdf#page=2) the review attributes the increased error on $|V_{ud}|$ to a more conservative nuclear structure uncertainty. The sum still reads 0.9985 while its error grows from 0.0005 to 0.0007.

**Kaon combination.** Write the published average as $s=(1-w)L+wM$, where $L$ is the semileptonic estimate and $M$ the leptonic one. The effective coefficient $w=(s-L)/(M-L)$ describes the position of the average between the displayed estimates. It need not equal a weight used in an underlying correlated fit.

| Edition | $L$ | $M$ | $s$ | Effective $w$ | Range under rounding |
|---|---:|---:|---:|---:|---:|
| [2018, pp. 3–4](https://pdg.lbl.gov/2018/reviews/rpp2018-rev-ckm-matrix.pdf#page=3) | 0.2231(8) | 0.2253(7) | 0.2243(5) | 0.5455 | 0.5000–0.5909 |
| [2020, p. 3](https://pdg.lbl.gov/2020/reviews/rpp2020-rev-ckm-matrix.pdf#page=3) | 0.2231(7) | 0.2252(5) | 0.2245(8) | 0.6667 | 0.6190–0.7143 |

With $L<s<M$, $w$ increases in $s$ and decreases in both channel values. Allow each central value half a last digit in either direction. The two ranges remain disjoint. Using bars for the midpoint of the two editions, the identity

$$
 \Delta s=(1-\bar w)\Delta L+\bar w\Delta M+
 (\bar M-\bar L)\Delta w
$$

assigns **−27.20** millionths of the shift in $s^2$ to the channel centres and **+116.96** to the changed effective coefficient after multiplication by the sum of the two $s$ values. Thus a change in the relative contribution of the channels is required to explain the upward shift. The 2020 review also reports scaling the error by 2.0. The archive alone does not determine the full covariance or the provenance of each updated uncertainty.

**Limits of the comparison.** The [2026 specialist review, Eq. (67.21)](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-vud-vus.pdf#page=5) prints 0.9983(6)(4) and states on [p. 1](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-vud-vus.pdf#page=1) that the tiny $|V_{ub}|^2$ contribution is neglected. Keep its treatment separate from the CKM review. Neither is an independent replication of the other. Across editions use the [unknown-covariance convention](data/history_covariance.yaml). With errors $a,b$, the standard error of the change lies between $|a-b|$ and $a+b$. For the 2018–2020 published sums that gives 0 to 0.0010. No significance for the shift follows without further information about reused inputs.

## Reproduction and scope

Run `python3 scripts/ckm_first_row.py` and `python3 -m pytest -q tests/test_ckm_first_row.py`. For a selected edition use `read()[year]` and `squares(row)` in the script. Direct `ub` and `ub_err` are in thousandths. Other magnitudes, including `fit_ub`, are absolute. Fields beginning with `p_` locate PDF pages. The reviewed rows and dates were extracted on 26 December 2026 using `pdftotext -layout`, with visual checks of 2020 p. 3 and 2026 p. 12. The two specialist reviews supply interpretation outside the matrix series. PDF rights remain with their holders. The archive stores numbers, source locators and file hashes.

To repeat extraction, put the CSV-linked PDFs in a temporary directory as `YEAR.pdf` and run `python3 scripts/ckm_first_row.py --extract DIRECTORY` to print the CSV. The series covers every year 2008 through 2026. Older editions remain unexamined in this series. A missing row before 2008 implies no conclusion about whether the quantity was defined or available. Earlier sources include the [2004](https://pdg.lbl.gov/2004/reviews/kmmixrpp.pdf) and [2006](https://pdg.lbl.gov/2006/reviews/kmmixrpp.pdf) CKM reviews under different filenames.
