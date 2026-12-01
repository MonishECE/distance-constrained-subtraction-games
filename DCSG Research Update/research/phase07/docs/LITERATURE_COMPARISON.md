# Literature-to-contribution comparison (research notebook, not submission citations)

**Later correction:** The 2012 report has a parameter-label ambiguity between its main game rule and later experimental tables. See `docs/phase6/PRIOR_ART_PARAMETER_AUDIT.md` before making any direct comparison.

These are externally found works. The team must read the actual source before claiming a novelty gap; internet search snippets alone cannot establish that no closely related theorem exists.

| Source | Game/model | Relevant contribution | Careful comparison to D(k,m) |
|---|---|---|---|
| Berlekamp–Conway–Guy, *Winning Ways*, Vol. 1 | Standard impartial normal-play games | P/N and SG foundations | Our rule remembers a previous move; fixed heap-size alone is insufficient |
| Albert–Nowakowski–Wolfe, *Lessons in Play*, 2nd ed. (2019) | General CGT teaching | Mathematical vocabulary, proof strategy | Pedagogical reference, not a claim of novelty |
| Urban Larsson and Indrajit Saha, *A brief conversation about subtraction games* (2024 arXiv / 2025 Games of No Chance 6) | Finite fixed subtraction sets | Review of surprisingly long eventual periods | Their ordinary finite move set is fixed; our legal moves depend on the prior removal |
| Shenxing Zhang, *On the linearity of the periods of subtraction games*, Theoretical Computer Science 985 (2024), 114350 | Ordinary finite subtraction sets with a varying parameter | Period length can depend linearly on parameters | Compare mechanisms, but do not treat the same affine dependence as novelty by itself |
| Aviezri Fraenkel, *Aperiodic Subtraction Games*, EJC 18(2) (2011), P19 | Modified subtraction games | Nontrivial periodicity phenomena under other rules | Shows the need to state assumptions and models precisely |
| Vladimir Gurvich, *On Repetition-free Subtraction Games and Vile-dopey Integers* (2012 report) | Memory-one game and generalized `|r-s|>m` model | Direct prior work: includes the generalized distance restriction | Reports numerical `m=1` patterns at `k=58,59`; do not claim those observations as new |
| István Miklós and Logan Post, *Superpolynomial period lengths of the winning positions in the subtraction game*, IJGT (2024) | Fixed subtraction sets and seeded variants | Long period phenomena | Emphasizes that finite-state upper bounds may be loose |

## Reading queue, by payoff

1. **Gurvich's repetition-free game**: line-by-line comparison of allowed moves and state, then check whether his proof methods generalize to `|r-s|>m`.
2. **Zhang (2024)**: find and study a period that is affine in a varying maximum move; compare the proof's finite template against the D(k,1) one.
3. **Larsson–Saha survey**: extract prior results about long periods and the limits of finite-state counting.
4. **Winning Ways / Lessons in Play**: independently re-derive the SG and P/N recurrences.
5. **ISEF award examples**: see Society for Science 2026 official MATHEMATICS winners for the distinction between a theorem and a large computational catalog.

## Source URLs checked (not generated bibliographic entries)

- https://arxiv.org/abs/2405.20054
- https://doi.org/10.1016/j.tcs.2023.114350
- https://www.combinatorics.org/ojs/index.php/eljc/article/view/v18i2p19
- https://link.springer.com/article/10.1007/s00182-024-00911-5
- https://paperzz.com/doc/7785513/on-the-repetition-free-subtraction-games-and-vile-dopey
- https://www.routledge.com/Lessons-in-Play-An-Introduction-to-Combinatorial-Game-Theory-Second-Edition/Albert-Nowakowski-Wolfe/p/book/9781032475660
- https://www.societyforscience.org/press-release/regeneron-isef-2026-full-awards/

## Originality decision

**Not decided.** The present audit does not show that the parameter regime hierarchy or universal run formulas appeared in prior literature; neither does it establish that they did not. A rigorous originality statement requires reading the closest previous-move papers, comparison of their exact rules, and checking their references. In particular, do not market 'eventual periodicity' as a new result in the broad theory of subtraction games.

## Critical 2026-11-20 correction: Gurvich is direct prior work

The earlier statement that Gurvich (2012) is merely an adjacent no-repetition variant was too weak. The report explicitly introduces the same `|r-s|>m` distance restriction and prints some of the same `m=1` outcomes. The numeric sequences at `k=58` and `k=59` were previously reported. Our exact finite-window proof for `k=58..78` is a different contribution from first numerical observation.

The `m=0` exact family is already covered by Gurvich's theorem. Do not put that family in a novelty claim.

The report's experimental expression for `k=57` with period `361` does not extend to all heap sizes: `n=419` is an exact counterexample under the repository recurrence. See `PRIOR_ART_OVERLAP.md` and the independent test. The report warns that its experimental patterns lack accurate proofs; this is not a challenge to its formally proved theorem.

Primary published-report identity: Vladimir Gurvich, *On repetition-free subtraction games and vile-dopey integers*, RUTCOR RRR 1-2012, Rutgers University (2012). Accessible web transcription: https://paperzz.com/doc/7785513/on-the-repetition-free-subtraction-games-and-vile-dopey. Check an original typeset copy before producing student-authored final references.
