# Originality and literature review

**Review date:** 10 December 2026.  
**Purpose:** Source-finding and mathematical comparison for student review. This is not a submission bibliography. Students must read the originals and write their own citations without generative AI.

## Conclusion

The game rule is **not new**. Gurvich's 2012 report defines the same successive-removal distance condition and prints four period formulas later certified by this project. The strongest defensible contribution candidates are the exact full-state interval classification, rigorous fixed-parameter proofs and certificates, the universal recurrence and run hierarchy, and later boundary/parameter results not located in the checked sources.

Do not claim a new game, a new class of previous-move games, first observation of the displayed formulas, or exhaustive literature novelty. Absence from the searched sources is not proof of originality.

## 1. Direct prior overlap: Gurvich 2012

**Verified source:** Vladimir Gurvich, “On Repetition-free Subtraction Games and Vile-dopey Integers,” RUTCOR Research Report RRR 1-2012, January 2012.

- Official report index: https://rutcor.rutgers.edu/2012.html
- Archived primary report: https://web.archive.org/web/20120712175546id_/http://rutcor.rutgers.edu/pub/rrr/reports2012/01_2012.pdf
- Access limitation: the live report PDF returned HTTP 403 during this review. The archived primary copy was used for the mathematical comparison.

Section 9 uses the same condition `|n'-n''|>m` for successive removals. Its original repetition-free game has `m=0`. Gurvich's `P_k` permits removals `1,...,k-1`, so the convention mapping is **Gurvich `P_(k+1)` ↔ repository `D(k,m)`**.

### Formulas already printed as unproved observations

| Repository case | Gurvich's printed observation | Comparison |
|---|---|---|
| `k=11, A=14` | `P_12={0,14+38a,26+38a}` | Same period 38 and residues `{0,14,26}` |
| `k=17, A=22` | `P_18={58a,22+58a,40+58a}` | Same period 58 and residues `{0,22,40}` |
| `k=58, A=86` | `P_59={204a,86+204a,145+204a}` | Exactly Theorem B at k=58 |
| `k=59, A=86` | `P_60={206a,86+206a,146+206a}` | Exactly Theorem B at k=59 |

Gurvich explicitly says that accurate proofs confirming these observations were not available there. Thus the proofs and certificates may be contribution candidates, but the numerical observations are prior work.

Gurvich's `P_58`, corresponding to `D(57,1)`, proposes period 361 and residues `{0,58,187,245,303}`. An independent recurrence in this review found that `n=419` is winning although `419 ≡ 58 (mod 361)`. Here `A_419={29}`, and previous-removal state 29 is losing at heap 390. This disproves that printed extrapolation, not a proved Gurvich theorem.

For `m=0`, Gurvich's Theorem 1 also covers a substantial vile-parameter case. Under the repository convention, if `v_2(k+1)` is even, the losing starting heaps are multiples of `k+1`. A complete `m=0` theory therefore cannot be presented as unexplored.

**Originality effect:** decisive narrowing. Replace “new game/class” and “adjacent literature only” with an exact rule and formula comparison.

## 2. Verified related literature

| Work | Stable source | Relevance and mathematical difference | Originality effect |
|---|---|---|---|
| Michael J. Whinihan, **“Fibonacci Nim”** (1963) | DOI https://doi.org/10.1080/00150517.1963.12431541; scan https://www.fq.math.ca/Scanned/1-4/whinihan.pdf | Previous move caps the next removal; losing heaps are Fibonacci numbers. Threshold memory, not a deleted distance band. First-move convention also differs. | Establishes early previous-move game theory; does not supply our rule. Page caveat: Crossref gives 9–14, while the scan ends at 13. |
| Allen J. Schwenk, **“Take-Away Games”** (1970) | DOI https://doi.org/10.1080/00150517.1970.12431083; scan https://www.fq.math.ca/Scanned/8-3/schwenk-a.pdf | Studies nondecreasing next-move caps based on the previous move and generalized Zeckendorf representations. | Close conceptual prior art, but our forbidden band is generally not such a cap rule. |
| Michael Zieve, **“Take-Away Games”** (1996), in *Games of No Chance*, MSRI 29, pp. 351–361 | https://library.slmath.org/books/Book29/files/zieve.pdf | Recurrence results for linear functions of the previous move. | Prior dynamic-take-away framework; different move geometry. |
| Urban Larsson and Simon Rubinstein-Salzedo, **“Grundy values of Fibonacci nim”** (2016), *International Journal of Game Theory* 45, 617–625 | DOI https://doi.org/10.1007/s00182-015-0473-y; https://arxiv.org/abs/1410.0332 | Computes SG values for Fibonacci Nim. | Relevant previous-move SG analysis, not the distance-band formulas. |
| Solomon W. Golomb, **“A mathematical investigation of games of ‘take-away’”** (1966), *Journal of Combinatorial Theory* 1(4), 443–458 | DOI https://doi.org/10.1016/S0021-9800(66)80016-9 | Classical finite-subtraction-game periodicity and shift-register framework. | Finite-memory periodicity is standard background, not a new phenomenon. |
| Richard K. Guy and Cedric A. B. Smith, **“The G-values of various games”** (1956), *Mathematical Proceedings of the Cambridge Philosophical Society* 52(3), 514–526 | DOI https://doi.org/10.1017/S0305004100031509 | Notes that previous moves can be built into a position. | State augmentation is not new. |
| Urban Larsson and Indrajit Saha, **“A brief conversation about subtraction games”** (2025), in *Games of No Chance 6* | DOI https://doi.org/10.1017/9781009565486.003; https://library.slmath.org/books/Book71/files/GONC6-02.pdf | Surveys ordinary subtraction-game periodicity and long periods. Appendix by Koki Suetsugu. | Useful background, no previous-move band. Publisher gives pp. 25–42; MSRI contents display 25–41. |
| Urban Larsson, Indrajit Saha, and Makoto Yokoo, **“Subtraction games in more than one dimension”** (2024), *Theoretical Computer Science* 1016, 114775 | DOI https://doi.org/10.1016/j.tcs.2024.114775; https://arxiv.org/abs/2307.12458 | Row/column periodicity for two-dimensional fixed subtraction rulesets. | Related regularity results, but no previous-move constraint or universal recurrence. |
| Shenxing Zhang, **“On the linearity of the periods of subtraction games”** (2024), *Theoretical Computer Science* 985, 114350 | DOI https://doi.org/10.1016/j.tcs.2023.114350 | Period/preperiod behavior when an additional move varies. | Affine-period comparison for ordinary fixed-subtraction-set games. |
| Jean-Paul Allouche and Jeffrey Shallit, ***Automatic Sequences*** (2003), Cambridge University Press | DOI https://doi.org/10.1017/CBO9780511546563 | Standard finite-automaton sequence framework. | Four-state automaticity is an application of established theory, not a new method. |
| Elizabeth J. Kupin, **“Subtraction Division Games”** (2012) | https://arxiv.org/abs/1201.0171; DOI https://doi.org/10.48550/arXiv.1201.0171 | Automatic SG sequences for subtraction/rounded-division moves. | Different legal moves; shows that automatic game sequences are established. |
| Bastien Mignoty, Antoine Renard, Michel Rigo, and Markus A. Whiteland, **“Automatic proofs in combinatorial game theory”** (2025), *International Journal of Game Theory* 54, article 35 | DOI https://doi.org/10.1007/s00182-025-00953-3; https://orbi.uliege.be/handle/2268/323845 | Walnut-based automatic proofs for Wythoff variants. | Related proof automation, not our recurrence or certificates. |
| Kai Liang, **“A Finite Automaton Approach to Combinatorial Games”** (2026, v2) | https://arxiv.org/abs/2608.13273; DOI https://doi.org/10.48550/arXiv.2608.13273 | Searches and verifies outcome DFAs for several games. | Recent preprint, not peer-reviewed metadata; no verified occurrence of our formulas. |

### Existing background entries checked

- R. Sprague, “Über mathematische Kampfspiele,” 1935, vol. 41, pp. 438–444: https://www.jstage.jst.go.jp/article/tmj1911/41/0/41_0_438/_article. Standard SG background.
- P. M. Grundy, “Mathematics and Games,” *Eureka* 2 (1939), pp. 6–8: https://oeis.org/A002188/a002188.pdf. Standard background; no DOI verified.
- Berlekamp, Conway, and Guy, *Winning Ways for Your Mathematical Plays*, vol. 1, 2nd ed., 2001: publisher page https://www.routledge.com/Winning-Ways-for-Your-Mathematical-Plays-Volume-1-2nd-Edition/Berlekamp-Conway-Guy/p/book/9781568811307. General theory, not the distance rule.

These citations are genuine, but the bibliography is incomplete without the closest previous-move and periodicity literature above.

## 3. OEIS checks

OEIS non-matches are search results, not proofs of novelty. No sequence was submitted or modified.

| Query | Result | Meaning |
|---|---|---|
| Universal binary prefix `1,1,1,1,1,0,1,0,1,1,1,0,0,0,1,0,0,0,0,0,0,0,1,1,1,1,1`: https://oeis.org/search?q=1%2C1%2C1%2C1%2C1%2C0%2C1%2C0%2C1%2C1%2C1%2C0%2C0%2C0%2C1%2C0%2C0%2C0%2C0%2C0%2C0%2C0%2C1%2C1%2C1%2C1%2C1 | No exact match; complement and initial-term variants also gave no match | No OEIS match found at query time |
| Run starts `6,8,14,22,30,54,86,118,214`: https://oeis.org/search?q=6%2C8%2C14%2C22%2C30%2C54%2C86%2C118%2C214 | No match; shortened queries through six terms also gave none | No exact interleaved run-start match found |
| Prefix `6,8,14,22,30` | Partial match to **A187217**, Omar E. Pol, toothpick additions: https://oeis.org/A187217 | Only a five-term accidental prefix; the next term is 22, not 54 |
| Middle subfamily `22,86,342,1366,5462,21846,...` | Exact formula family **A047849**, Clark Kimberling, `a(n)=(4^n+2)/3`: https://oeis.org/A047849 | `G_(2t+3,1)=A047849(t+2)`; these constants are not new as an integer sequence |
| Other two run-start subfamilies | No exact matches in the searches performed | Search evidence only |

## 4. Claim-by-claim status

| Claim | Assessment |
|---|---|
| Distance-constrained game is new | **Disproved by Gurvich 2012.** |
| Eventual periodicity for fixed parameters | Symbolic consequence of standard finite-memory arguments; specific row formulation may still be useful. |
| Exact full-state interval formula | Strong contribution candidate; no equivalent found in checked sources. Further searching remains necessary. |
| Theorem B and small-group formulas | k=58,59 and the A=14/A=22 cases are prior unproved observations. Their rigorous certification is the possible contribution. |
| Universal recurrence and run hierarchy | Promising specific result; no exact earlier statement located. General automatic-sequence machinery is established. |
| Twelve certified intervals and boundary data | Plausible new proof/dataset contribution; no comparable later hierarchy located. |
| Endpoint law | Internal conjecture. “No closed form is known” must mean “no proof is known to the authors,” not a global literature assertion. |
| General finite-state or automatic-proof method | Established method, not a new contribution by itself. |

## 5. Search limits and next work

This was not a citation-complete search of MathSciNet, zbMATH, every paywalled monograph, or all languages. Not every book was read cover to cover. The remaining risk is earlier work on the exact interval theorem, universal recurrence, and later hierarchy.

Students should independently read Gurvich Section 9, Whinihan, Schwenk, Golomb, and the automatic-sequence references before making an originality statement. Record exact page numbers and the ruleset convention from the original sources.
