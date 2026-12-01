# Prior research: parameter definition and novelty controls

**Status:** Primary-source comparison completed for the cited 2012 RUTCOR report's rules and relevant experimental table. A full originality search is still open.

## Rule conventions must be stated first

The repository uses `D(k,m)` with removal size `1 <= r <= min(k,n)`. Its `k` is the **largest removal**.

Gurvich's 2012 paper states the basic no-repeat game using `1 <= r <= k-1`. Later, in the 'Further generalizations and computer experiments' section, the report introduces the distance restriction `|r-s|>m` and prints patterns labeled `P_k`. The table values for `m=1` and `k=56,57,58,59` match the repository convention **in the tested initial range**. This appears to be a parameter convention issue in the report. Do not silently assume the tables have the same `k-1` convention as the opening definition.

The independent test in the overlay checks:

| Repo maximum removal | First losing starting heaps |
|---|---|
| `k=56` | `0,57,183,240,297,371,428,485` |
| `k=57` | `0,58,187,245,303,361,490` |
| `k=58` | `0,86,145,204,290,349,408,494` |
| `k=59` | `0,86,146,206,292,352,412,498` |

The paper reports the early `k=57,58,59` patterns. These are earlier **observations**. The 2012 report expressly warns that its generalized-rule experimental examples lack complete proofs.

## Exact warning on `k=57`

The report's printed expression for `P_57` looks 361-periodic. Under the repository's exact recurrence, `n=419` is not a losing start. The winning move is removal `29`, leaving `(390,29)`, where the next player loses. The report labels these as computer observations, not as a proved infinite theorem. Thus this counterexample does not refute a proved theorem.

## Contribution language to use

- **Known before this project:** The rule `|r-s|>m` and the `m=1, k=58,59` experimental patterns.
- **What this repository establishes:** Fixed-parameter exact finite certificates and induction for `k=58..78` and for larger listed regimes, if all certificates are accepted. This is stronger than a short experimental sequence.
- **Still open:** Whether the universal run hierarchy, automaton, dyadic density, endpoint laws, and uniform finite-parameter proofs are new in the literature. Numerical agreement cannot settle originality.

## Source identification for independent student reading

1. Vladimir Gurvich, *On repetition-free subtraction games and vile-dopey integers*, RUTCOR Research Report RRR 1-2012 (January 2012). Read the abstract, page 1, and the 'Further generalizations and computer experiments' section. Accessible transcription: https://paperzz.com/doc/7785513/on-the-repetition-free-subtraction-games-and-vile-dopey
2. Shenxing Zhang, *On the linearity of the periods of subtraction games*, *Theoretical Computer Science* 985 (2024), article 114350. DOI: https://doi.org/10.1016/j.tcs.2023.114350. Model: ordinary subtraction sets, not the same history rule.
3. Jean-Paul Allouche and Jeffrey Shallit, *Automatic Sequences: Theory, Applications, Generalizations*, Cambridge University Press (2003). Publisher page: https://www.cambridge.org/core/books/automatic-sequences/B092437A099192BA22DE4CF638142558. Compare standard automaton methods before claiming them as new.
4. Urban Larsson and Indrajit Saha, *A brief conversation about subtraction games* (2024 preprint; 2025 collection). https://arxiv.org/abs/2405.20054. Survey of ordinary subtraction games.
5. Aviezri S. Fraenkel, *Aperiodic Subtraction Games*, *Electronic Journal of Combinatorics* 18(2) (2011), P19. https://doi.org/10.37236/2015. Different move rules; relevant to aperiodicity questions.

These are **reading records**, not student submission citations. The team must inspect each source and prepare its own citation list.
