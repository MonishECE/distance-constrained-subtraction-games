# Literature and originality review — Phase 8

This file identifies relevant published work. It does not claim a complete search of the mathematical literature.

## 1. Earlier memory-dependent subtraction games

**Vladimir Gurvich (2012).** *On Repetition-free Subtraction Games and Vile-dopey Integers*. RUTCOR Research Report RRR-01-2012. Read: https://paperzz.com/doc/7785513/on-the-repetition-free-subtraction-games-and-vile-dopey

The paper studies games that remember a player's previous removal. Its primary rule uses removals from 1 through `k-1`. The present repository uses removals from 1 through `k`. Match the conventions before comparing parameter values. The earlier report contains results for the no-repeat rule and examples of related numerical patterns. The game idea is not new to this team.

**Research action:** Compare the exact Theorems A, B, and C against the report. Do not claim that the full rule is original.

## 2. Periods that change with a parameter

**Shenxing Zhang (2024).** *On the Linearity of the Periods of Subtraction Games*, Theoretical Computer Science 985, 114350. DOI: https://doi.org/10.1016/j.tcs.2023.114350

This paper studies ordinary subtraction games with a fixed finite move set plus a varying move. It gives relevant methods and examples. Its model does not impose the same previous-move distance rule.

**Research action:** Explain the difference between a parameter-dependent period in an ordinary subtraction game and the state-dependent periods in this repository.

## 3. Automatic sequences and finite automata

**Jean-Paul Allouche and Jeffrey Shallit (2003).** *Automatic Sequences: Theory, Applications, Generalizations*. Cambridge University Press. Overview: https://cs.uwaterloo.ca/~shallit/asas.html

The book explains the finite-automaton tools used by the universal binary sequence. Start with the definition of a 2-automatic sequence and the binary-input transition rule.

**Kai Liang (2026).** *A Finite Automaton Approach to Combinatorial Games*, arXiv:2608.13273, submitted August 13, 2026. Abstract: https://arxiv.org/abs/2608.13273

This recent paper presents finite-automaton methods for solving and verifying combinatorial games. It does not, from its abstract alone, establish this project's exact formulas. Read the full method before making a broad originality claim about using automata in game theory.

## 4. What can be claimed now

- The original game rule has published precedent.
- The team has exact proofs and computer-assisted proofs for stated, finite parameter ranges.
- A new independent fixed-parameter certificate was produced at each proposed `j=25` endpoint. The two endpoints do not prove the whole interval.
- The first-restricted-heap result is proved from the universal row theorem. Its originality is **not established**.
- The general upper-endpoint formula is an **open conjecture**.

## 5. Study plan for the next proof

1. Reproduce the exact interval recurrence without looking at old code.
2. Prove the first-restricted-heap theorem from the universal row theorem.
3. Derive `C=10u-6` and the three residue classes of `u`.
4. Understand why the observed extra removals have size near `7u/3`.
5. Find a parameter-uniform formula for the finite-game rows at `C+d` for `d=2,3,4,5`.
6. Try to prove the local formula by an inductive invariant. Search for counterexamples at every parameter boundary.
7. Only after that, attempt the full interval proof.

All final competition submission text must be written and checked by the student researchers under the applicable rules.
