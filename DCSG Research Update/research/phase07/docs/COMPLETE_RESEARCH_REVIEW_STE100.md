# Complete research review — simplified technical English

**Project:** Distance-Constrained Subtraction Games  
**Review date:** November 19, 2026 (US Central)  
**Research team:** Monish Krishna Bandaru, Rithwik Krishna Gummadi, and Santosh Krishna Reddy.  
**Writing method:** ASD-STE100 Issue 9 principles, with an approximate 80% style target.  
**Restriction:** This is a technical learning note. It is not a student's ISEF research plan, abstract, poster, or final paper.

## 1. Read this note first

The team studies a take-away game. Two players move in turn. The game starts with one heap of counters. A player removes counters. A special rule compares the new removal with the preceding removal.

The project has established mathematical results. It also has verified computer-assisted results. A general theorem about the upper parameter boundaries is still open. A long list of computer tests cannot replace this missing proof.

Use three status labels:

- **PROVED:** A mathematical argument covers every case in its stated scope.
- **COMPUTER-ASSISTED PROOF:** Exact finite calculations give the base cases of a stated induction. The induction covers all heap sizes for each checked parameter.
- **OPEN:** No complete proof is available. Data can support a conjecture, but data do not prove it.

Use **PRIOR RESULT** when an earlier source contains the result or the rule. Use **TESTED** for a finite experiment without an induction bridge.

## 2. Define the game

Let `n` be the number of counters in the heap. Let `k` be the maximum removal. Let `m` be the distance restriction. Let `s` be the preceding removal. Let `r` be the new removal.

The new removal must satisfy both conditions:

$$
1\le r\le\min(k,n),\qquad |r-s|>m.
$$

The first player has no preceding removal. This player only follows the first condition. A player who has no legal move loses.

### Simple example

Let `k=5`, `m=1`, and `s=3`. A new removal of 2, 3, or 4 is not legal. A new removal of 1 or 5 is legal when enough counters remain.

Two states with the same heap size can have different outcomes. The last removal changes the legal moves. Thus, the state must include both `n` and `s`.

A **P-position** is a position where the player to move loses with correct play. An **N-position** is a position where that player can win.

## 3. The exact game recurrence

Write `Q_n` for the set of preceding removals `s` that make `(n,s)` losing. Write `A_n` for the removals that reach a losing child state:

$$
A_n=\{r:1\le r\le\min(k,n),\;r\in Q_{n-r}\}.
$$

For the empty heap, `Q_0={1,...,k}`. The starting heap `n` is losing exactly when `A_n` is empty.

The recurrence separates two questions. First, ask whether a removal reaches a losing state. Then ask whether the distance rule allows that removal.

## 4. Theorem A — interval rows and periodicity

**Plain English.** A losing-state row has a simple shape. It is empty, full, or one interval. This makes the solver faster and the proof easier to follow.

If `A_n` is empty, every preceding removal gives a losing state. Otherwise the losing row equals

$$
Q_n=\bigl[\max(1,\max A_n-m),\min(k,\min A_n+m)\bigr]\cap\mathbb Z.
$$

An interval with its lower endpoint above its upper endpoint is empty.

**Proof idea.** A state is losing when no move into `A_n` satisfies the distance rule. Thus every `r` in `A_n` must satisfy `|r-s|<=m`. Intersect these conditions. The result is the displayed interval.

For fixed `k,m`, each row depends on the preceding `k` rows. There are finitely many possible windows of `k` rows. A repeated window gives identical future windows. This proves **eventual periodicity** for fixed finite parameters.

**Limit.** Eventual periodicity does not give an exact period formula. It also does not give a formula that works for every `k`.

## 5. Theorem B — one certified family

**Plain English.** The project proves a specific starting-position pattern for 21 values of `k`. These values are `58` through `78`. The distance parameter is `m=1`.

For each of these values, a starting heap `n` is losing exactly when

$$
n\bmod(2k+88)\in\{0,86,k+87\}.
$$

The least positive starting period is `2k+88`.

**Proof method.** The solver calculates exact rows. It finds two equal windows of `k` complete rows. The windows are separated by the proposed period `p`. It also checks the complete initial bridge. Mathematical induction then proves equality for all later rows.

The independent checks verify every one of the 21 cases. Adjacent parameters do not satisfy the same formula. For example, the formula fails at `k=79`.

**Scope.** The theorem covers all heap sizes for each of these 21 fixed parameters. It does not prove an infinite family of parameter values.

## 6. Theorem C — the universal game

The universal game removes the upper limit on a removal. The distance rule remains. Define `r(n)=1` when the universal losing-state row is not empty. Otherwise define `r(n)=0`.

For `n>=5`, the original proof gives

$$
r(2n)=1-r(n),\qquad r(2n+1)=1-\max(r(n),r(n+1)).
$$

The known initial values determine the complete sequence. The proof also gives exact formulas for the maximal runs of ones.

### A four-state automaton

Set `V(n)=(r(n),r(n+1))`. Only four pair values are possible. Each binary digit updates the pair by a fixed rule. Thus the universal sequence is **2-automatic**. One value can be calculated in time proportional to the number of binary digits of `n`.

This is a deduction from the established universal recurrence. Its originality has not been established in the literature.

### A density result

On the interval from `5*2^t` through `6*2^t-1`, the fraction of ones approaches `2/3` for even `t`. It approaches `1/3` for odd `t`. Therefore the universal binary sequence has **no natural density**.

This result concerns the unrestricted game. It does not contradict eventual periodicity for each fixed finite `k`.

## 7. Fixed-parameter certificate hierarchy

The team reports twelve parameter intervals through group `j=13`. There are **10,323** fixed parameter pairs. The exact C++ verifier recalculated every pair. It checked repeated-state windows and the full induction bridge.

**Fresh Phase 7 check:** All 10,323 cases passed again. The new witness data match the Phase 6 witness data byte for byte.

A second fixed-range result is also established. Exactly **10,251** of these pairs have a certificate with starting window `t=0`. Their complete losing-state rows repeat from heap size zero with the proposed period. The other 72 pairs use later repeated windows.

**Limit.** A full fixed-parameter replay is not a proof for every future group `j`. The 10,251 result describes a finite collection. It does not show that the seven-parameter boundary layer continues forever.

## 8. The main open theorem — upper endpoints

For odd `j>=7`, the second candidate family uses

$$
A_j=\frac{2+8\cdot 2^j}{3}.
$$

Let `K_j` be its upper parameter boundary. The notes report these known values:

| `j` | `A_j` | Reported `K_j` | Evidence |
|---|---:|---:|---|
| 7 | 342 | 313 | Certified interval |
| 9 | 1,366 | 1,251 | Certified interval |
| 11 | 5,462 | 5,007 | Certified interval |
| 13 | 21,846 | 20,025 | Certified interval |
| 15 | 87,382 | 80,099 | Endpoint probe only |
| 17 | 349,526 | 320,399 | Endpoint probe only |

The proposed endpoint law uses a correction that depends on `j mod 6`:

$$
K_j=\begin{cases}
(11\cdot2^{j+1}+1)/9&j\equiv1\pmod6,\\
(11\cdot2^{j+1}-5)/9&j\equiv3\pmod6,\\
(11\cdot2^{j+1}+7)/9&j\equiv5\pmod6.
\end{cases}
$$

The numbers agree with the recorded values. This is **not** a proof for all `j`.

### The known boundary obstruction

Set `p=2k+A+2` and `h=A/2`. If `h` belongs to the losing row `Q_(p+h)`, the first player can remove `h` counters from `p+A`. This leaves the opponent in a losing state. The proposed residue pattern predicts that `p+A` is losing. Thus the pattern fails.

This conditional lemma is proved. The missing task is to prove the required row membership for all eligible groups. The team must also prove the proposed pattern on every parameter inside each future interval.

The identity `A_j=4*A_(j-2)-2` can help with an induction between groups. It does not prove the game-state transition on its own.

## 9. A simple exact parameter family

**Proposition.** If `k>=3` and `m>=k-2`, every nonempty starting heap is winning.

**Proof.** If `n=1`, remove the one counter. If `n>=2`, remove two counters. Every later removal differs from two by at most `k-2`. Thus the next player has no legal move. The first player wins. This completes the proof.

This is an elementary uniform result. It is useful for learning and for solver tests. It is not the difficult `m=1` theorem for large `k`. No originality claim is made.

## 10. What the prior literature changes

Gurvich's 2012 report already gives the memory-based game rule. It also describes the `|r-s|>m` extension and lists numerical examples for `m=1`. The report states that these computer observations have no accurate supporting proofs.

The paper's primary parameter convention uses allowed removals `1` through `k-1`. The present project uses `1` through `k`. Compare exact rules and examples before comparing parameter labels.

The team must not claim to have invented the earlier game rule or its reported examples. A stronger contribution is its exact fixed-parameter certification method, verified extensions, and clearly stated symbolic results. Further originality review remains necessary.

Research on the periods of ordinary fixed-move subtraction games provides useful background. That research studies different state rules. It does not automatically settle this game's parameter hierarchy.

## 11. What the team has verified

| Task | Exact status | What it does not establish |
|---|---|---|
| Theorem A | Symbolic proof reviewed | An exact parameter-dependent period |
| Theorem B | 21 computer-assisted proofs checked | An infinite family in `k` |
| Universal recurrence | Symbolic proof reviewed | A finite-game regime formula |
| Run hierarchy | Symbolic identities and long sequence check | A complete novelty claim |
| Full regime hierarchy | 10,323 C++ cases replayed | The proposed formula for all odd `j` |
| Immediate rows | 10,251 certified finite cases | A universal seven-parameter rule |
| General endpoint equation | Arithmetic and finite checks only | A theorem |
| Original source paper build | Not executed | Compilation of original `paper/main.tex` |
| GitHub branch integration | Blocked | Any change to `main` |

## 12. The Elephant–Goldfish two-pass review

This is a review procedure, not a separate mathematical model.

**Elephant pass — preserve context.** Check the exact game definition. Compare new claims with previous research. Preserve source history. Keep authorship and verification records. Confirm that the status of every theorem remains consistent.

**Goldfish pass — independent check.** Read each claim as a new reader. Recompute small examples. Search for counterexamples. Ask which assumptions the proof uses. Do not trust a stored PASS label without the stated test method.

The two passes detect different failures. A consistent history cannot replace an independent proof. A new computation cannot replace the literature review.

## 13. Unfinished work in priority order

**Priority 1 — Uniform theorem.** Derive formulas for the complete game-state rows. Start with the stable interior and the seven-parameter boundary layer. Prove the formulas by induction on `j` or another suitable parameter.

**Priority 2 — Exact upper boundary.** Prove the blocker-row membership at `k=K_j+1`. Prove the template for every `k` in the proposed regime. Test lower and upper boundary cases.

**Priority 3 — Source integration.** Apply reviewed text corrections on a new GitHub branch. Keep canonical source files and original certificates. Run the original combined suite. Then compile the original integrated manuscript twice.

**Priority 4 — Originality.** Compare the precise new theorem statements with prior research. Record the differences in definitions, proof methods, and assumptions. Do not make a novelty claim without this check.

**Priority 5 — Student ownership.** Each researcher should explain and reproduce their contribution. Record AI assistance, computation, and proof checks. Students must write their own ISEF submission materials.

## 14. Reading sources to inspect

These are research reading links. They are not prewritten ISEF bibliography entries.

- Gurvich, 2012, RUTCOR research report index: https://rutcor.rutgers.edu/2012.html
- Larsson and Saha, 2024, *A brief conversation about subtraction games*: https://arxiv.org/abs/2405.20054
- *On the linearity of the periods of subtraction games*: https://doi.org/10.1016/j.tcs.2023.114350
- Allouche and Shallit, *Automatic Sequences*, Cambridge University Press: https://www.cambridge.org/core/books/automatic-sequences/
- Official ASD-STE100 standard information: https://www.asd-ste100.org/about_STE.html
- ISEF research rules: https://www.societyforscience.org/isef/international-rules/rules-for-all-projects/

## 15. Research integrity and limits

The ISEF 2027 rules require independent student research and correct credit. They prohibit AI-written research plans, abstracts, posters, and citations. Follow the current official rules and any stricter affiliated-fair instructions.

The writing in this note follows ASD-STE100 principles where practical. It is not certified by the ASD standards organization. Symbols, equations, and research terms require precision that a plain-language rule cannot always provide.

**Final technical status:** The fixed-parameter evidence is strong and reproducible. The central all-group upper-endpoint theorem is still open. No source edits were pushed to GitHub in this review.
