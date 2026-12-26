# When did the early CKM first-row deficit change?

[Edition inputs](data/ckm_early.yaml) · [Dated sources and hashes](data/ckm_early_sources.csv) · [Replay](scripts/ckm_early.py) · [2008–2026](ckm-first-row.md) · [Issue 7](https://github.com/arivero/pdghist/issues/7)

**The kaon evidence changed in 2005, a year before the general CKM review changed its conclusion.** The 2005 update retained the 2004 review byte for byte. Its separate long-lived neutral kaon listing already raised the electron partial rate from 7.50(8) to 7.83(8) million decays per second. With the 2004 nuclear/neutron and bottom inputs and one fixed kaon conversion, that one channel moves the first-row sum from 0.99660 to 0.99873. A simultaneous change in the muon-to-electron ratio distinguishes the shift from a common normalization effect.

**The next change is visible first in the November 2007 specialist review.** Replaying nine superallowed transitions attributes most of the increase in the nuclear result to the combined correction in the decay law. The general review still carried the 2006 values. An edition date alone therefore does not identify which information entered a test.

Use $d=|V_{ud}|$, $s=|V_{us}|$, $b=|V_{ub}|$ and $S=d^2+s^2+b^2$. The numerical replays below use displayed central values. Parentheses give quoted errors on the last digits. A shift in millionths is an absolute difference times $10^6$.

## 1. The early record

The [PDG archive](https://pdg.lbl.gov/rpp-archive/) includes partial updates, scans and PostScript. The [data file](data/ckm_early.yaml) distinguishes these stages.

* **1973–1978.** A screen of contents, supplements and selected weak-decay sections located no comparable three-entry table. The precise pages are in `screen`. This is a coverage limit. The earlier two-generation Cabibbo problem is separate.
* **[1980, S41](https://pdg.lbl.gov/rpp-archive/files/RevModPhys.52.S1.pdf#page=41) and [1982, p. 26](https://pdg.lbl.gov/rpp-archive/files/Physics-Letters-B-1982-v111.pdf#page=47).** The KM parameter entries give $d=0.9737(25)$, $s=0.219(11)$ and $b=0.06(6)$. Under unitarity the first two imply $b=0.0628$ with a first-order independent error of 0.0545. This numerical agreement alone cannot identify how the entry was obtained. [Shrock, pp. 159–160](https://lss.fnal.gov/conf/C8206282/pg159.pdf#page=1) describes the generalized Cabibbo fit, kaon-mixing constraints and separate B-decay bounds. The table supplies no independent point determination of $b$ for this test.
* **[1984, S296–297](https://pdg.lbl.gov/rpp-archive/files/RevModPhys.56.S1.pdf#page=296), [1986, pp. 74–75](https://pdg.lbl.gov/rpp-archive/files/Physics-Letters-B-1986-v170.pdf#page=73) and [1988, pp. 107–108](https://pdg.lbl.gov/rpp-archive/files/Physics-Letters-B-1988-v204.pdf#page=107).** The semileptonic limits on $b/|V_{cb}|$ are 0.15, 0.19 and 0.20. The 1986 review also gives a stronger 0.14 under an enlarged spectral window. The 1988 lower limit 0.07 depends on an interpretation of baryonic B decays. For the input choices entering the reviews, the partial sums $d^2+s^2$ are 0.99605, 0.99538 and 0.99831. No point value of $b$ is substituted.
* **1990–2001.** Multiply the quoted semileptonic ratio by the separately quoted $|V_{cb}|$. **2002–2007.** Use the quoted magnitude $b$ directly. The constrained matrices stay separate. The archive stores the marginal 90% ranges through 2005 and the fitted values with asymmetric errors thereafter. A branching-fraction fit that imposes $\sum_i B_i=1$ on a kaon is consistent with testing CKM unitarity independently.

| Editions | $d$ | $s$ | $1000b$ used | Replayed $S$ | Diagnostic error |
|---|---:|---:|---:|---:|---:|
| [1990](https://pdg.lbl.gov/rpp-archive/files/Physics-Letters-B-1990-v239.pdf#page=73) | 0.9744(10) | 0.2205(18) | 3.96 | 0.998091 | 0.002104 |
| [1992](https://pdg.lbl.gov/rpp-archive/files/PhysRevD.45.S1.pdf#page=122) | 0.9744(10) | 0.2205(18) | 4.30 | 0.998094 | 0.002104 |
| [1994](https://pdg.lbl.gov/rpp-archive/files/PhysRevD.50.1173.pdf#page=146) | 0.9744(10) | 0.2205(18) | 3.20 | 0.998086 | 0.002104 |
| [1995](https://pdg.lbl.gov/1995/kmmixrpp.ps) · [1996](https://pdg.lbl.gov/1996/kmmixrpp.ps) | 0.9736(10) | 0.2205(18) | 3.28 | 0.996528 | 0.002103 |
| [1997](https://pdg.lbl.gov/1997/kmmixrpp.ps) · [1998](https://pdg.lbl.gov/1998/kmmixrpp.pdf#page=3) | 0.9740(10) | 0.2196(23) | 3.16 | 0.996910 | 0.002194 |
| [1999](https://pdg.lbl.gov/1999/kmmixrpp.pdf#page=3) · [2000](https://pdg.lbl.gov/2000/kmmixrpp.pdf#page=3) · [2001](https://pdg.lbl.gov/2001/kmmixrpp.pdf#page=3) | 0.9735(8) | 0.2196(23) | 3.618 | 0.995939 | 0.001856 |
| [2002](https://pdg.lbl.gov/2002/kmmixrpp.pdf#page=3) · [2003](https://pdg.lbl.gov/2003/) | 0.9734(8) | 0.2196(26) | 3.6(7) | 0.995745 | 0.001931 |
| [2004](https://pdg.lbl.gov/2004/reviews/kmmixrpp.pdf#page=3) · [2005](https://pdg.lbl.gov/2005/reviews/kmmixrpp.pdf#page=3) | 0.9738(5) | 0.2200(26) | 3.67(47) | 0.996700 | 0.001502 |
| [2006](https://pdg.lbl.gov/2006/reviews/kmmixrpp.pdf#page=2) · [2007](https://pdg.lbl.gov/2007/reviews/kmmixrpp.pdf#page=2) | 0.97377(27) | 0.2257(21) | 4.31(30) | 0.999187 | 0.001084 |

The last column uses first-order propagation with independent errors on the original entries, including the two factors for $b$ when applicable. It is an illustrative scale. The reviews discuss non-Gaussian theory uncertainties. The [2002 figure of about 2.7 standard deviations](https://pdg.lbl.gov/2002/kmmixrpp.pdf#page=6) refers to a different error choice. The [2004 review](https://pdg.lbl.gov/2004/reviews/kmmixrpp.pdf#page=6) reports more than two. The [2006 direct sum](https://pdg.lbl.gov/2006/reviews/kmmixrpp.pdf#page=13) is 0.9992(11). Earlier sums in this table are reconstructions. The 2003 archive links to the [2002 reviews](https://pdg.lbl.gov/2002/contents_sports.html). The PostScript file in the 1997 archive carries a January 1998 footer. Grouped rows show the same selected numbers and share evidence.

### Two changes of input selection

In 1996 the kaon determination 0.2196(23) entered an average with a hyperon result 0.222(3). In 1997 the review retained the same kaon value alone, citing model dependence in the hyperon extractions. This accounts for a fall in $s^2$ of 396.09 millionths with no movement in the quoted kaon centre.

Between 2002 and 2004 the nuclear and neutron numbers remained 0.9740(5) and 0.9725(13). In 2002 an extra flat nuclear uncertainty of 0.0005 was included. In 2004 it was removed. The effective neutron weight $(d_{\rm nuc}-d)/(d_{\rm nuc}-d_n)$ fell from 0.400 to 0.133. Even allowing each centre half a last digit gives disjoint intervals [0.333, 0.467] and [0.067, 0.200]. As a sensitivity check, using nuclear error scales 0.0010 and 0.0005 in inverse-variance averages gives 0.973442(793) and 0.973807(467), respectively. Both reproduce the displayed results after rounding. This check does not reconstruct the treatment of the flat uncertainty. Of the 955.23 millionths by which the replayed sum rose, 778.88 came from the change in $d^2$.

## 2. The change inside the 2005 update

From the [2004](https://pdg.lbl.gov/2004/reviews/kmmixrpp.pdf#page=3) to [2006](https://pdg.lbl.gov/2006/reviews/kmmixrpp.pdf#page=3) general reviews the contributions in millionths were −58.427 from $d^2$, +2540.490 from $s^2$ and +5.107 from $b^2$. The [earlier issue calculation](https://github.com/arivero/pdghist/issues/7#issuecomment-8100339023) identified the kaon term. To resolve its timing, use the fitted neutral-kaon partial rates on page 4 of each listing. The last column uses the separately printed fit ratio. Each is a different summary of overlapping inputs.

| Listing | Electron rate in $10^6\,{\rm s}^{-1}$ | Muon rate in $10^6\,{\rm s}^{-1}$ | Fit $\chi^2$/dof | Muon/electron ratio |
|---|---:|---:|---:|---:|
| [2002](https://pdg.lbl.gov/2002/s013.pdf#page=4) | 7.50(8) | 5.25(7) | 43.6/40 | [0.701(9)](https://pdg.lbl.gov/2002/s013.pdf#page=5) |
| [2004](https://pdg.lbl.gov/2004/listings/s013.pdf#page=4) | 7.50(8) | 5.25(7) | 43.7/42 | [0.701(9)](https://pdg.lbl.gov/2004/listings/s013.pdf#page=5) |
| [2005](https://pdg.lbl.gov/2005/listings/s013.pdf#page=4) | 7.83(8) | 5.22(8) | 78.0/17 | [0.667(11)](https://pdg.lbl.gov/2005/listings/s013.pdf#page=6) |
| [2006](https://pdg.lbl.gov/2006/listings/s013.pdf#page=4) | 7.92(4) | 5.285(24) | 14.8/10 | [0.6668(32)](https://pdg.lbl.gov/2006/listings/s013.pdf#page=6) |
| [2007](https://pdg.lbl.gov/2007/listings/s013.pdf#page=4) | 7.928(35) | 5.287(24) | 28.0/14 | [0.6669(28)](https://pdg.lbl.gov/2007/listings/s013.pdf#page=6) |

The 2005 fit shows strong internal tension. Its [ratio inputs](https://pdg.lbl.gov/2005/listings/s013.pdf#page=6) include KTeV at 0.6640(14)(22) and the earlier CHO measurement at 0.702(11). The update also lists [the NA48 electron-to-two-track ratio](https://pdg.lbl.gov/2005/listings/s013.pdf#page=8). In [2006, pp. 5–6](https://pdg.lbl.gov/2006/listings/s013.pdf#page=5), KTeV and KLOE enter via branching fractions with their correlations. The separately quoted ratios from the experiments are excluded from that fit to avoid reuse. The [specialist review, p. 5](https://pdg.lbl.gov/2006/reviews/vud_vus_s013233.pdf#page=5) identifies treatment of radiation in older experiments as a possible source of the disagreement. The published rows cannot separate that effect from every change of data selection.

**A prediction using only 2004 inputs.** Suppose the selected $s^2$ scaled with the neutral electron partial rate alone at unchanged calibration. With the 2004 $d,b,s$, exact unitarity would then require a rate ratio $(1-d^2-b^2)/s^2=1.06818$ relative to 2004. The 2005 listing gives 1.044, implying $S=0.998830$ under this assumption. This is a retrospective one-channel test of scale. The 2004 extraction also used charged kaons.

**A fixed-convention replay.** For a neutral mode $i$, use the [2006 specialist decay law, Eq. (9)](https://pdg.lbl.gov/2006/reviews/vud_vus_s013233.pdf#page=4),

$$
 s_i^2 = \frac{192\pi^3\hbar\,\Gamma_i}
 {G_F^2 m_{K^0}^5 S_{\rm EW}(1+\delta_i) f_+(0)^2 I_i}.
$$

Take rates in inverse seconds, the [2006 constants](https://pdg.lbl.gov/2006/reviews/consrpp.pdf), [neutral mass](https://pdg.lbl.gov/2006/tables/mxxx.pdf#page=22) and [pp. 7–8](https://pdg.lbl.gov/2006/reviews/vud_vus_s013233.pdf#page=7) for the phase-space integrals, radiative corrections and $f_+(0)=0.961(8)$. Keep the 2004 $d,b$ fixed across rows. The last column shows a first-order independent-input diagnostic for the electron sum with the quoted errors, taking $S_{\rm EW}$ fixed.

| Rate year | $s_e$ | $s_\mu$ | $S_e$ | $S_\mu$ | $(1-S_e)/\sigma_e$ |
|---|---:|---:|---:|---:|---:|
| 2004 | 0.219778 | 0.225006 | 0.996602 | 0.998928 | 2.41 |
| 2005 | 0.224561 | 0.224362 | 0.998728 | 0.998638 | 0.89 |
| 2006 | 0.225848 | 0.225755 | 0.999307 | 0.999265 | 0.51 |
| 2007 | 0.225962 | 0.225797 | 0.999359 | 0.999284 | 0.47 |

From 2004 to 2006 the electron rate moves $S_e$ by +2704.94 millionths, against +337.52 for the muon channel. The electron rate alone has sufficient leverage for the entire published shift. As a sensitivity to printed precision, reconstruct the electron rate instead from the [2004](https://pdg.lbl.gov/2004/listings/s013.pdf#page=2) and [2006](https://pdg.lbl.gov/2006/listings/s013.pdf#page=2) branching fractions and fitted lifetimes. With $g=1/\tau$ and bars denoting two-edition midpoints, $\Delta(Bg)=\bar g\Delta B+\bar B\Delta g$ gives +2152.29 and +636.54 millionths. The difference from the rate calculation is compatible with rounding the listed rates. These reconstructions do not reproduce the full multimode average.

**A check free of the common normalization.** For $R=\Gamma_\mu/\Gamma_e$ the lifetime, $s$, $f_+(0)$, $G_F$ and common short-distance factor all cancel. The 2006 choices for $(1+\delta_i)I_i$ predict $R=0.66785$. The fitted ratio had already shifted near that value in 2005. Changing only a common normalization could never shift this ratio. Changes in channel-dependent radiation, acceptance or phase space can.

For a fixed estimand and marginal standard errors $a,b$, any shared covariance gives $\sigma_{\rm change}\le a+b$. From 2004 to 2006 the electron rate changed by at least $0.42/(0.08+0.04)=3.50$ such errors, and $R$ by at least $0.0342/(0.009+0.0032)=2.80$. Use these as separate sensitivity bounds at printed precision. They are neither independent tests nor a significance for CKM violation. The archive retains the correlations of the fitted branching fractions with one another and the total width. Here the published errors on each fitted rate and ratio already incorporate the fit treatment. The [cross-edition covariance](data/history_covariance.yaml) is unknown.

**An internal check of the source.** The [2006 specialist Table 2](https://pdg.lbl.gov/2006/reviews/vud_vus_s013233.pdf#page=5) lists a separate selection of recent data. Its two central ratios $B_i/\Gamma_i$ imply lifetimes 51.0875 and 51.0884 ns. Half-digit rounding permits 51.078–51.097 and 51.074–51.103 ns. Both miss the 50.98(21) ns in [Table 3](https://pdg.lbl.gov/2006/reviews/vud_vus_s013233.pdf#page=7) at the level of central-value arithmetic. The difference is smaller than the quoted lifetime error. The source does not establish its cause. The 51.5(4) ns **average** in Table 3 and the 51.8(4) ns **fit** used above are both recorded on [the 2004 listing, p. 2](https://pdg.lbl.gov/2004/listings/s013.pdf#page=2).

## 3. What moved the nine nuclear transitions in 2007?

The [2007 general CKM test](https://pdg.lbl.gov/2007/reviews/kmmixrpp.pdf#page=13) still gives 0.9992(11). Blucher and Marciano give [0.9992(5)(9) in 2006](https://pdg.lbl.gov/2006/reviews/vud_vus_s013233.pdf#page=9) and [0.9999(5)(9) in November 2007](https://pdg.lbl.gov/2007/reviews/vud_vus_s013233.pdf#page=7), neglecting $b^2$ in their discussion. The displayed change in $d^2$ contributes +798.66 millionths and the change in $s^2$ contributes −90.24. Their [2007 account, p. 2](https://pdg.lbl.gov/2007/reviews/vud_vus_s013233.pdf#page=2) attributes the nuclear shift mainly to a reevaluation of isospin-breaking Coulomb corrections. How much can one infer from the printed transition tables alone?

Use Table 1 on page 3 of the [2006](https://pdg.lbl.gov/2006/reviews/vud_vus_s013233.pdf#page=3) and [2007](https://pdg.lbl.gov/2007/reviews/vud_vus_s013233.pdf#page=3) specialist reviews. For nucleus $j$ write $F_j=ft_j$ for the tabulated product in seconds, $d_j$ for the extracted magnitude and $e_j$ for its first error. Only this error sets the weight $w_j=e_j^{-2}/\sum_k e_k^{-2}$. The other two errors are common and must remain outside the average. This gives $d=0.97377348$ and $0.97418436$ with first errors 0.000107 and 0.000134. The published values are 0.97377(27) and 0.97418(27) including common errors.

In both reviews Eq. (3) gives $d_j^2=2984.48\,{\rm s}/[F_j(1+RC_j)]$. Extract the effective factor $A_j=d_j\sqrt{F_j}$. For choices of edition $i,k,l$ for the product, total correction and weight respectively, calculate

$$
 D(i,k,l)=\sum_j w_{lj}\,d_{kj}\sqrt{F_{kj}/F_{ij}}.
$$

Start all three choices in 2006 and change one at a time to 2007. The increments add to the same difference in each of the six orders. The mean is a symmetric attribution of the interactions between inputs. The ranges measure dependence on order, with no probability interpretation.

| Updated input | Mean shift in $d$, millionths | Minimum | Maximum |
|---|---:|---:|---:|
| Tabulated $ft$ | +48.62 | +45.60 | +51.64 |
| Effective total correction | +344.15 | +324.62 | +363.69 |
| Weights | +18.11 | −4.40 | +40.61 |

**The correction term still contributes more than two thirds after rounding.** Use subscripts 0,1 for the two editions. Holding either set of $ft$ fixed, the per-nucleus correction increment is

$$
 d_1\sqrt{F_1/F_0}-d_0
 \quad\text{or}\quad
 d_1-d_0\sqrt{F_0/F_1}.
$$

Both increase in $d_1,F_1$ and decrease in $d_0,F_0$. Minimize each by allowing half a last digit in every printed centre. Subtract $287\times10^{-6}$ from each lower endpoint. To bound the weighted sum from below, use the largest allowed first error for each positive remainder and the smallest for each negative one, again within half a digit. The unnormalized sum remains positive for both weight years and both $ft$ choices. The [check](scripts/ckm_early.py) encloses square roots by integer arithmetic. The two printed means allow a total increase of at most 420 millionths. Thus the lower bound of 287 exceeds two thirds of the increase for all six paths consistent with those rounded values.

**Could one universal correction suffice?** A common rescaling of $1+RC$ would give every nucleus the same $R_j=(F_jd_j^2)_{2007}/(F_jd_j^2)_{2006}$. The lightest and heaviest entries move in opposite directions. Allowing half a last digit in each factor gives $R({}^{10}\mathrm{C})<0.99983$ and $R({}^{54}\mathrm{Co})>1.00208$. The double ratio for cobalt over carbon is 1.002368, bounded between 1.002260 and 1.002475. This excludes a single universal rescaling as a description of the printed update.

This identifies the contribution of the aggregate $RC$ factor in the tabulated relation. Isolating its Coulomb component requires the underlying correction calculations. Changes in $ft$, error assignments and corrections need not be physically independent. Rounding bounds address transcription precision only.

## Sources and replay

Run `python3 scripts/ckm_early.py` and `python3 -m pytest -q tests/test_ckm_early.py` from the repository root. To check a private set of originals, save each URL under its `file` name in the [manifest](data/ckm_early_sources.csv) and run `python3 scripts/ckm_early.py --verify DIRECTORY`. The hashes check the specific bytes read. The numerical tests separately check the transcribed rows and deductions.

The sources are PDG *Review of Particle Properties* and *Review of Particle Physics* editions retrieved on 26 December 2026. Review dates, PDF page numbers, printed page equivalents for older scans, and equation locators are split between the manifest and [input file](data/ckm_early.yaml). F. J. Gilman wrote the 1984 appendix, Gilman and K. Kleinknecht the 1986 account, and Gilman, Kleinknecht and B. Renk the 1988–2005 reviews. A. Ceccucci, Z. Ligeti and Y. Sakai wrote the 2006 general review. E. Blucher and W. J. Marciano wrote the specialist reviews. File dates can postdate the underlying review. The site labels on partial updates take precedence in the edition column.

The archive contains numerical extracts and original analysis. Rights in the originals remain with their holders. The extraction used page renders of early scans, Ghostscript for the three PostScript files and `pdftotext -layout` for text-bearing sources, with visual checks of the transition tables, rates and specialist lifetime comparison. Coverage is limited to the specified sections. This leaves earlier two-generation measurements, the original experimental radiation corrections, cross-edition covariances and a detector-level reconstruction outside the replay.
