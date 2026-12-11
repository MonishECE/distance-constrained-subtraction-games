# From Theorem A to the endpoint-law theorem

Prepared 11 December 2026 for the Distance-Constrained Subtraction Games research group.

Companion reading: [`theorem-a-derivation.pdf`](theorem-a-derivation.pdf).

## 0. Set expectations honestly

You are not expected to “discover a major theorem” by following a recipe. The current repository contains:

1. a complete proof of Theorem A;
2. certified finite parameter intervals;
3. a proved universal recurrence and run hierarchy;
4. a concrete conjectural upper-endpoint law;
5. a known missing link: the parameter-uniform transition-row induction.

The endpoint-law problem is research-level even though it is finite to state. A realistic ISEF project does not need to solve the entire uniform hierarchy to be mathematically respectable. A correctly proved special case, a sharp counterexample, or a precise reduction can be substantial work.

Do not claim that a pattern has been “proved” after 30 successful tests. The endpoint theorem is not certified merely because it works for every tested parameter.

## 1. The exact target

For odd `j>=7`, define

```text
A_j = (2 + 8*2^j)/3
K_j = (11*2^(j+1) + 1)/9   if j ≡ 1 (mod 6)
K_j = (11*2^(j+1) - 5)/9   if j ≡ 3 (mod 6)
K_j = (11*2^(j+1) + 7)/9   if j ≡ 5 (mod 6)
```

The template in question is

```text
P_0(n;k) iff n mod (2k + A_j + 2) ∈ {0, A_j, k + A_j + 1}.
```

There are three different claims, in increasing difficulty. Keep them separate in notebooks, slides, and papers.

### Level I — local failure at the candidate upper endpoint

Prove uniformly that at `k=K_j+1`, the candidate template fails at

```text
N = p + A_j,     p = 2(K_j+1) + A_j + 2.
```

This is a bounded, explicit row calculation. It is still nontrivial because the rows must be identified for arbitrarily large `j`.

### Level II — the endpoint is sharp relative to a certified interval

Prove that every integer `k` from the lower boundary through `K_j` satisfies the template, and that `K_j+1` fails. This is the actual upper-endpoint theorem for the interval.

### Level III — the complete regime hierarchy

Prove the same for all three run families, all applicable `j`, and every parameter in each interval. This is substantially harder and should not be the first goal.

A student project can be valuable at Level I, especially if the proof identifies a reusable row invariant. Level II is a plausible ambitious finish. Level III is a thesis-level undertaking.

## 2. Prerequisites in the correct order

### Stage 1: proof literacy, 2–4 weeks

Study these until you can prove, without notes:

- direct proof;
- contradiction;
- strong induction;
- invariants;
- pigeonhole principle;
- intersection of sets;
- modular arithmetic;
- finite vs infinite statements.

Best free/low-cost sources:

- Richard Hammack, *Book of Proof*, third edition: <https://richardhammack.github.io/BookOfProof/>
- Oscar Levin, *Discrete Mathematics: An Open Introduction*: <https://discrete.openmathbooks.org/>
- Richard Hammack material includes many exercises and solutions; do not read a solution before writing a genuine attempt.

Minimum competency test:

1. Prove “every intersection of at most `n` intervals is an interval” for `n>=0`.
2. Prove that a deterministic finite-state machine reading a finite binary word repeats a state if it runs long enough.
3. Prove that a sequence determined entirely by its previous `k` entries is eventually periodic.
4. Explain normal play and P/N positions without using the words “good move” as a definition.
5. Prove that a finite list of equalities is not a proof of an arbitrary infinite family.

### Stage 2: combinatorial games, 1–2 weeks

Read selectively, not cover to cover:

- Elwyn Berlekamp, John Horton Conway, and Richard Guy, *Winning Ways for Your Mathematical Plays*. Use it to learn game-state thinking, not as a substitute for deriving this game.
- Aaron Siegel, *Combinatorial Game Theory*, Graduate Studies in Mathematics 146: <https://doi.org/10.1090/gsm/146>.
- Aaron Siegel is a standard modern reference. Learn P/N positions, disjunctive sum conventions, and why finite impartial games have recursive outcomes.

Focus on these questions:

1. What is an impartial game?
2. Why does the unrestricted first move differ from every later move here?
3. What is a P-position?
4. Why is ordinary heap size insufficient after the first move?
5. How do strategy stealing and strategy-pairing differ from finite-state recurrence?
6. Why can a position be periodic but the full state not repeat from `n=0`?

### Stage 3: this game’s proof architecture, 1 week

Read [`theorem-a-derivation.pdf`](theorem-a-derivation.pdf) and the repository’s:

- `paper/theorems/theorem_A.tex`
- `paper/theorems/theorem_B.tex`
- `paper/theorems/theorem_C.tex`
- `notes/A14_FOURTH_LOSS.md`
- `notes/ENDPOINT_LAW_REVIEW.md`

Write these proofs from a blank page:

1. Theorem A interval formula.
2. Finite-memory recurrence.
3. Window repetition lemma.
4. Starting-position bridge.
5. Universal recurrence `r(2m)=1-r(m)` and `r(2m+1)=1-max{r(m),r(m+1)}`.
6. Doubling lemma for zero-runs.

If step 6 takes several days, that is normal. If step 1 still requires notes, do not begin endpoint analysis yet.

### Stage 4: computation as a laboratory, 1 week

Learn enough Python to derive—not merely run—the numbers:

- integer arithmetic and integer division;
- lists and bitsets conceptually;
- functions and tests;
- reading JSON/CSV;
- exact union/intersection logic;
- `unittest`;
- Git status/diff/commit/branch.

Work through:

- `src/full_state_analysis.py`
- `src/fast_solver.py`
- `methodology/theorem_B/verify_theorems_ab.py`
- `tests/test_game_solvers.py`

For each function, answer:

1. What does it compute?
2. What is the input contract?
3. What would constitute a wrong answer?
4. How does the code know it is right?
5. Which independent method checks it?

### Stage 5: automatic sequences, only after Stages 1–4

Read selected sections, not the whole monograph:

- Allouche and Shallit, *Automatic Sequences: Theory, Applications, Generalizations*: <https://doi.org/10.1017/CBO9780511546563>

Focus on:

1. finite automata and their accepted languages;
2. automatic sequences;
3. 2-kernels;
4. the idea that a sequence can have a finite generating automaton;
5. why an automaton gives structure, not automatically a subtraction-game theorem.

This literature matters because the universal sequence has a finite-state description. It does not prove the finite-game endpoint law by itself.

## 3. Prior work you must understand before claiming novelty

Use `literature/ORIGINALITY_REVIEW.md` as the source inventory.

### Gurvich 2012

Gurvich defines the same successive-removal rule and prints several period statements as unproved observations. Your response must be precise:

- the rules are not new;
- the four displayed formulas are prior observations, not new discoveries;
- your possible contributions are proofs, classifications, explanations, and later results;
- “no proof existed” must be tied to Gurvich’s own statement, not to your inability to find a proof;
- do not imply that the repository’s proof is a completion of his theorem unless that claim is actually established.

Archive: <https://web.archive.org/web/20120712175546id_/http://rutcor.rutgers.edu/pub/rrr/reports2012/01_2012.pdf>

### Other closest material

- Whinihan, “Fibonacci Nim,” doi:10.1080/00150517.1963.12431541.
- Schwenk, “Take-Away Games,” doi:10.1080/00150517.1970.12431083.
- Golomb, “A mathematical investigation of games of ‘take-away’,” doi:10.1016/S0021-9800(66)80016-9.
- Larsson, Saha, and Yokoo, “Subtraction games in more than one dimension,” doi:10.1016/j.tcs.2024.114775.
- Automatic sequences and finite automata as above.

Your originality claim must be narrower than “subtraction games have not been studied.” They have.

## 4. A proof strategy that can actually be executed

### Phase 1: freeze the target theorem

Choose exactly one target:

**Option A — Level I:** Uniform failure at `K_j+1`.

**Option B — Level II:** Full upper endpoint for family `j≡3 mod 6` first.

**Option C — Level III:** Full hierarchy. Do not choose this first.

Write this at the top of every research note:

```text
Claim being attacked:
Exact parameters:
What is known:
What is not known:
What would disprove it:
What would count as proof:
```

### Phase 2: derive the endpoint algebra yourself

Starting from scratch, derive:

1. `A = (2+8·2^j)/3`,
2. the three possible `u mod 3` cases,
3. `C = G_{j+2,0} = 10u-6`,
4. the candidate proposed removals `E(u)`,
5. the child heap sizes `p+u-e`,
6. why `B_h` must be contained in `[h-1,h+1]` to make the candidate template fail.

Do not copy the phase-8 table until you can regenerate every line.

Required deliverable:

> A one-page derivation, with no computer output, showing how `p`, `u`, `A`, `C`, `h`, and `N=p+A` are related.

### Phase 3: local row lemma

Formulate and attempt:

> For every odd `j≥7`, at candidate parameter `k=K_j+1`, the rows near `p+u` and `p+h` have the formulas found in the extended compute-and-check experiments.

List the exact row claims separately for:

- `u ≡ 0 mod 3`,
- `u ≡ 1 mod 3`,
- `u ≡ 2 mod 3`.

For each case, perform the following:

1. Identify every possible `r`.
2. Show the proposed interval is contained in `Q`.
3. Show every other removal fails.
4. Identify the exact previous rows required by each induction step.
5. Verify base cases for the smallest odd `j` in that residue class.

Do not use a large scan as a substitute for steps 2–4.

### Phase 4: induction step over j

This is the research crux. Test whether a substitution

\[
j\mapsto j+6
\]

maps:

- `A` to `64A - c` for an explicit constant `c`;
- `u` to `64u - c`;
- `K` to an affine function of `K`;
- universal run lengths by predictable scaling;
- the induction hypotheses to themselves.

Write the equations before running any code. If the transformation does not close the recurrence, record exactly why. That failure condition is itself a result.

### Phase 5: only then prove the failure

Once the local rows are established, the failure at `N=p+A` follows from the definition of a winning removal. Write this as a chain:

1. Show `r=u` reaches a losing state, or another explicit removal does.
2. Show the template predicts `N` is P.
3. Conclude the template is false.

Do not state that the entire proposed interval is valid until the positive side is proved.

### Phase 6: the much harder sufficiency direction

To prove the endpoint itself, additionally show every lower allowed `k` satisfies the template. This is a much larger induction over a two-dimensional region: `n` and `k`.

The practical attack is:

1. prove one residue class `j` mod 6;
2. partition heaps into blocks aligned with universal runs;
3. derive the row interval for each block from universal rows;
4. show the induction survives the block boundaries;
5. prove both sides of the upper endpoint.

If this takes more than six weeks without a stable reduction, narrow the theorem. Do not conceal the remaining gap.

## 5. Suggested 18-week schedule

This assumes approximately 10–15 focused hours per week. Compress it only if your affiliated fair’s deadlines require it.

### Weeks 1–2: foundations

- Book of Proof through sets, functions, induction, and proof strategy.
- Derive Theorem A line by line.
- Reproduce `theorem-a-derivation.pdf` from memory.
- Submit the derivation to a mentor or teammate for line-by-line checking.

Deliverable: theorem-A proof without notes.

### Weeks 3–4: finite games and certificates

- Implement a tiny solver yourself, without copying this repository.
- Prove the full-state window lemma and starting bridge.
- Verify one certificate by hand on paper.
- Learn to distinguish: proof, exact finite check, finite scan, conjecture.

Deliverable: one independent solver and one verified certificate.

### Weeks 5–6: universal recurrence

- Derive the base rows.
- Prove both recurrences.
- Derive the doubling lemma.
- Explain why run starts follow the displayed formulas.

Deliverable: a 3-page explanation with no computer output.

### Weeks 7–8: endpoint algebra and reproducible computation

- Derive `A`, `u`, `C`, `E(u)`, and `N`.
- Make a table for every residue class mod 3.
- Verify the candidate formulas against `j=7,9,...,25`.
- Write a short counterexample-first test suite.

Deliverable: one page of algebra and one test file.

### Weeks 9–12: local row proof

- Prove row formulas for one residue class.
- Write the proof in the format of Lemma X.1, Lemma X.2, Theorem X.
- Ask another team member to attack each lemma independently.
- Check whether the proof uses only universal rows or finite `k=K_j+1` rows.

Deliverable: a polished local lemma or a precise list of failed induction steps.

### Weeks 13–14: failure theorem

- Combine the lemmas into the endpoint-failure theorem.
- Verify the statement for the smallest eligible group.
- Prove no hidden assumption is needed.
- Record what is still not proved.

Deliverable: a submission-ready theorem draft, even if its scope is narrow.

### Weeks 15–16: sufficiency attempt or scope reduction

If the lower-side proof is not stable, stop expanding it and choose one:

- publish the upper-endpoint obstruction only;
- prove one residue class completely;
- prove a finite bound with all parameters explicit;
- document the barrier as a conjecture with exact counterexample conditions.

Do not let an unfinished proof contaminate completed work.

### Weeks 17–18: communication and compliance

- Student-authored outline and abstract.
- Figures generated from verified scripts.
- Literature and citation review.
- Practice judge questioning using `isef/JUDGE_INTERVIEW_QUESTIONS.md`.
- Practice offline demo using `isef/LIVE_VERIFICATION_DEMO.md`.
- Confirm dates with the local affiliated fair.

## 6. Concrete ISEF-facing calendar

These are planning targets, not official deadlines. Your affiliated fair controls the real schedule.

- **December 11, 2026:** freeze current claim scope. Read all repository rules and sources.
- **December 18, 2026:** contact project advisor/SRC; confirm continuation status, team size, forms, and abstract rules.
- **January 8, 2027:** theorem-A and recurrence oral exam within the team.
- **January 22, 2027:** endpoint algebra derivation complete.
- **February 5, 2027:** first complete local-row proof attempt.
- **February 19, 2027:** submission-quality claim statement fixed.
- **Early February to early March:** local fair deadlines, depending on the region. Treat this as the real deadline, not ISEF itself.
- **March–April:** revision,SRC review, interviews, local/state advancement.
- **May 8–14, 2027:** Regeneron ISEF, if selected.

If your local fair is in January, move every date above forward and shrink scope immediately. A correct narrow theorem beats an ambitious incomplete claim.

## 7. What counts as meaningful progress

Track these artifacts, not mood:

| Milestone | Completed when |
|---|---|
| Claim table | Every sentence says proof / certificate / conjecture |
| Endpoint algebra | Derived without opening the notes |
| Row lemma | Peer reproduces it from statement alone |
| Failure theorem | One residue class proved, then generalized |
| Independent solver | Agreed on at least one parameter not used in discovery |
| Literature table | Every nearby claim has a source, page, and difference |
| Oral explanation | Each teammate can explain it without notes |
| Failure log | Every failed approach has a recorded reason |

## 8. Work on originality before writing

For every sentence beginning “We discovered…”, ask:

1. Did Gurvich already state this as an observation?
2. Is this statement proved here for the first time in this project?
3. Is it new mathematics, a new proof, or only a new verification?
4. Is it already implied by an existing theorem?
5. What exact dependency does it use?

Use the phrase **“we give a proof of …”** only when the proof is actually complete. Use **“we certify…”** for fixed parameters. Use **“we conjecture…”** only for unproved statements.

## 9. Research integrity rules

- The students write the abstract and poster in their own words.
- AI may help explain code or check a calculation only if the fair permits it and it is disclosed.
- AI must not generate citations you have not opened.
- Keep negative results. A failed uniform proof is evidence that the target is hard.
- Do not present 10,000 successful scans as 10,000 proofs.
- Do not delete counterexamples to make a pattern look cleaner.
- A stronger theorem is worse than a weaker theorem plus an honest gap.

## 10. Immediate next actions

1. Read `theorem-a-derivation.tex` and reproduce Theorem A without looking.
2. Re-derive the universal recurrence in a fresh notebook.
3. Write the one-page endpoint algebra derivation.
4. Choose Level I as the first target.
5. Select one residue class, preferably `j≡3 mod 6`, and derive its first local row formula by hand.
6. Discuss exactly what the local fair requires by December 18.
7. Bring the draft proof and the endpoint algebra page to the next mentor meeting.

## 11. A realistic final claim ladder

- **Bronze-level honest claim:** “We proved that the previously verified game has eventual periodicity and certified the listed fixed parameters.”
- **Silver-level honest claim:** “We proved a uniform row lemma that yields the proposed failure at one explicit infinite boundary family.”
- **Gold-level honest claim:** “We proved the endpoint law for a residue class or a complete infinite family with a correct method.”
- **Misleading claim to avoid:** “We proved the entire hierarchy because our program passed many tests.”

The achievement is in the last true sentence you can defend under questioning.
