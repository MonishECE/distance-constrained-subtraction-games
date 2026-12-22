# Student Study Guide

This guide is a plan for three high school students who are taking AP Calculus BC.
It is **not** a record of completed student work.
It is a learning and verification resource made with AI assistance on 2026-12-22.
See the repository's [AI_USE.md](../AI_USE.md) for the disclosure record.

**The rule for using this package:**
students must reconstruct and understand the mathematics themselves before they present it as their research.
Do not present AI-written text or a script you cannot explain as your own contribution.
Do not use this package to generate an official abstract, poster, research plan, or citation list.
Applicable fair rules require students to write those materials themselves.

## 1. Who this guide is for

- Three students working as a team.
- Each student has calculus background but limited experience with discrete mathematics, combinatorial games, and formal proofs.
- Target total effort: **30–45 focused hours per student**, within the original 25–45 hour target.
- The module table below plans 34–45 hours as a safe estimate; strong students may finish in about 30 hours. Do not weaken the proofs to save time.

## 2. Learning outcomes

By the end of the study plan, each student should be able to:

1. State the rules of `D(k, m)` and decide whether a move is legal.
2. Explain P-positions, N-positions, the row `Q_n`, and the set `A_n`.
3. Prove Theorem A1 (the interval formula) without notes.
4. Prove the finite-memory lemma and the pigeonhole periodicity theorem.
5. Explain why Theorem B is a computer-assisted proof and reproduce the `k = 58` certificate.
6. Prove the universal interval lemma, the finite-game restriction, the base rows, the candidate-removal lemma, the even and odd steps, and the even-odd recurrence for `t ≥ 5`.
7. Explain the difference between the universal row indicator `r(n)` and a starting-position outcome.
8. Classify each claim in the repository as symbolic proof, computer-assisted proof, computational evidence, or open/conjecture.
9. Run the verification scripts, read their output, and explain what is and is not checked.
10. Answer likely judge questions in their own words.

## 3. Time plan

The emphasis follows the requested guidance: Theorem A is the centerpiece (about 50% of the research focus), Theorem B is a supporting application (about 20%), and Theorem C is the simplified advanced result (about 30%). Theorem A gets the largest single block of study time; the Theorem C block is longer than Theorem B because it carries six proof lemmas.
The time estimates below total 34–45 hours.

| Module | Main files | Estimated time per student | Why this time |
|---|---|---:|---|
| 0. Setup and reading the rules | `README.md`, `simplified/README.md` | 1–2 h | Clone, run scripts, learn the game |
| 1. Mathematical foundations | `MATHEMATICAL_FOUNDATIONS.md` | 3–4 h | Sets, intervals, induction, pigeonhole |
| 2. Theorem A | `THEOREM_A.md`, `WORKED_EXAMPLES.md` Part A | 10–12 h | Main proof, two proofs, benchmark |
| 3. Theorem B | `THEOREM_B.md`, `WORKED_EXAMPLES.md` Part B | 5–7 h | Two lemmas, certificate, period distinction |
| 4. Theorem C | `THEOREM_C.md`, `WORKED_EXAMPLES.md` Part C | 8–10 h | Six lemmas (C1–C6), strong induction, base cases |
| 5. Verification and benchmark | `verify_examples.py`, `benchmark_interval.py` | 3–4 h | Run, read, modify, cross-check |
| 6. Practice and oral defense | `PRACTICE_QUESTIONS.md` | 4–6 h | Written answers and mock judge questions |
| **Total** | | **34–45 h** | Adjust to your team's schedule |

A feasible calendar is 8–10 weeks:

- **Weeks 1–2:** setup and foundations. Run `verify_examples.py` on day one, then learn what it checks.
- **Weeks 3–4:** Theorem A. Write the proof from memory at the end of week 4.
- **Week 5:** Theorem B. Reproduce the `k = 58` certificate with your own code if possible.
- **Weeks 6–7:** Theorem C. Focus on the six lemmas (C1–C6) and the boundary `t = 4`.
- **Week 8:** verification, benchmark, and review of errors and limitations.
- **Weeks 9–10:** practice questions, oral defense, and your own writing for fair materials.

## 4. Team plan

The three students share all three theorems, but each student can lead one area.
A lead prepares explanations and checks the others' understanding; a lead does not own the right to skip another area.

| Role | Lead area | Also responsible for |
|---|---|---|
| Student 1 | Theorem A and the interval proof | Explaining the benchmark and its limits |
| Student 2 | Theorem B and the window/bridge certificate | Running the independent verification and checking evidence files |
| Student 3 | Theorem C and the even-odd recurrence | Checking the indicator-vs-start distinction and the excluded claims |

Rotate the explainer at every session.
Each student must be able to present every theorem at the board.

**Do not fake contributions or research logs.**
If a student did not do a piece of work, record that honestly.
If AI helped, record it in [AI_USE.md](../AI_USE.md).
The repository commit history shows who committed, not who understood the work.

## 5. Prerequisite check

Before Theorem A, each student should answer these questions correctly:

1. In `D(5, 2)` with `s = 3`, list the legal removals. (None.)
2. Define `Q_n` and `A_n` in words.
3. Explain why start `n` is P exactly when `A_n = ∅`.
4. Write `|r − s| ≤ m` as a double inequality. (`r − m ≤ s ≤ r + m`.)
5. Explain weak induction and strong induction.
6. State the pigeonhole principle.

If any answer is unclear, reread the relevant section of [MATHEMATICAL_FOUNDATIONS.md](MATHEMATICAL_FOUNDATIONS.md).
Do not continue until all six are easy.

## 6. Module-by-module plan

### Module 1: Mathematical foundations (3–4 h)

**Read:** Sections 2–11 of [MATHEMATICAL_FOUNDATIONS.md](MATHEMATICAL_FOUNDATIONS.md).

**Do:**

- Write your own definition and example for each of: P-position, N-position, row, `A_n`, interval, intersection, eventual periodicity, residue class, strong induction.
- Work the seven check questions at the end of the foundations chapter.
- Explain to a partner, without notes, why `Q_n` can be full even if `A_n` is not empty.

**You are ready when:** you can write the definitions from memory and give a correct small example for each.

### Module 2: Theorem A (10–12 h)

**Read:** [THEOREM_A.md](THEOREM_A.md), Sections 1–8; [WORKED_EXAMPLES.md](WORKED_EXAMPLES.md), EX-A1 to EX-A5.

**Do:**

1. On paper, prove Theorem A1 from the rules. Do not copy the guide.
   Check each step against the guide afterward.
2. Prove Lemma A2 and Theorem A3 from memory. Say why the bound is `2^(k²)`.
3. Verify by hand the table for `D(5, 1)` up to `n = 5`.
4. Run `python simplified/verify_examples.py` and read the output.
5. Run `python simplified/benchmark_interval.py` (it takes some seconds) and read the CSV.
6. Explain why the count ratio is smaller than `k` and why it grows with `k`.
7. List what Theorem A does not say (least period, closed form, uniform in `k`).

**Checkpoint questions:**

- Why does `A_n = ∅` give a full row?
- Why is the converse false? Give the `D(3, 1)`, `n = 4` example.
- Why is a non-full row at most `2m + 1` entries?
- Why does the proof need induction after the pigeonhole step?
- Give an example where the row sequence has a nonzero preperiod.

**Common mistakes:**

- Writing "`Q_n` is full iff `A_n = ∅`".
- Thinking `Q_n = ∅` means start `n` is P.
- Thinking the bound `2^(k²)` is the actual period.
- Forgetting that the starting outcome depends on `A_n = ∅`, not on `Q_n`.

**You are ready when:** you can prove Theorem A1 and Theorem A3 on the board in under 15 minutes, with correct quantifiers, and answer the checkpoint questions.

### Module 3: Theorem B (5–7 h)

**Read:** [THEOREM_B.md](THEOREM_B.md), Sections 1–8; [WORKED_EXAMPLES.md](WORKED_EXAMPLES.md), EX-B1 to EX-B5.

**Do:**

1. Compute the losing starts of `D(58, 1)` with your own small program through `n = 400`.
   Check the first values and the gaps.
2. Prove Lemma B1 and Lemma B2 on paper.
   Pay attention to why the row-period argument is guaranteed to apply to starting outcomes from `n = t + k` onward (not necessarily earlier).
3. Check the window equality for `k = 58` by code. Print which rows are equal and how many rows are interval/full/empty.
4. Verify the bridge end `319` by arithmetic.
5. Prove the least-period claim for `k = 58` using the shift-orbit argument.
6. Run `python methodology/theorem_B/verify_theorems_ab.py` and inspect the 21-row CSV.
7. Explain the `k = 53`, `A = 54` example and why the full-state certificate uses `162`, not `54`.
8. Explain what the failures at `k = 57` and `k = 79` show.

**Checkpoint questions:**

- Why does a repeated `k`-row window force all later rows to repeat?
- Why is the bridge checked through `t + k + p − 1` and not only through `t + p`?
- Why is `204` the least starting period for `k = 58`?
- Is the least starting period always equal to the least full-state period?
- What exactly is computer-assisted, and what is symbolic, in Theorem B?

**Common mistakes:**

- Thinking the finite list through `n = 400` proves the formula for all `n`.
- Assuming the least starting period is a full-state period.
- Forgetting that the bridge is inclusive.
- Calling Theorem B a uniform theorem for all `k`.
- Claiming the range extends beyond `58..78`.

**You are ready when:** you can explain the certificate in five minutes with the picture, prove both lemmas, and explain why the two boundary values fail.

### Module 4: Theorem C (8–10 h)

**Read:** [THEOREM_C.md](THEOREM_C.md), Sections 1–9; [WORKED_EXAMPLES.md](WORKED_EXAMPLES.md), EX-C1 to EX-C6.

**Do:**

1. Compute `Q_0, ..., Q_9` and `r(0), ..., r(9)` by hand.
2. Prove Lemma C1 (universal interval formula). Explain why `Q_0` is special.
3. Prove Lemma C4 (candidate removals) carefully for both parities.
4. Prove Lemma C5 and Lemma C6.
5. Write the strong induction proof of Theorem C from memory.
6. Compute `r(10), ..., r(23)` by the recurrence, then check with the direct solver.
7. Show both formulas fail at `t = 4`.
8. Explain, with the table in EX-C6, why `r(n)` is not a starting outcome.
9. Run `python simplified/verify_examples.py` and read the Theorem C checks.

**Checkpoint questions:**

- Why is `r = n` always in `A_n` in the universal game?
- Why are the only other candidates near `n/2`?
- Why does an even index flip `r(t)`?
- Why does an odd index need both `r(t)` and `r(t + 1)` to be zero?
- Where exactly is the assumption `t ≥ 5` used?
- Give three examples where `r(n) = 1` but the start `n` is N.

**Common mistakes:**

- Treating `r(n)` as the starting outcome.
- Using the recurrence at `t = 4`.
- Forgetting the base values or treating `Q_0` as empty.
- Using `r(n) = 1` to claim start `n` is P.
- Claiming Theorem C proves the finite-game template.
- Using the letter `m` for both the distance parameter and the half-index. This guide uses `t` to avoid that clash.

**You are ready when:** you can prove all six lemmas and the theorem on the board, and explain the difference between `r(n)` and a start outcome to a non-specialist.

### Module 5: Verification and benchmark (3–4 h)

**Do:**

1. Run all of these from the repository root and record the output:

   ```sh
   python simplified/verify_examples.py
   python simplified/benchmark_interval.py
   python simplified/make_figures.py
   python src/verify_package.py
   python src/check_j13_evidence.py
   python src/evidence_manifest.py --check
   ```

2. Run `python -O simplified/verify_examples.py`.
   It must fail with the assertions message.
   Explain why optimized Python is dangerous for verification.
3. Open `simplified/benchmarks/interval_benchmark.csv`.
   Pick one row and explain what each column means.
4. Modify a copy of `verify_examples.py` in a scratch folder: change one expected value and watch it fail.
   Do not commit the broken copy.
5. Write a one-page explanation of the difference between:
   - symbolic proof,
   - finite certificate plus induction,
   - computational support only,
   - conjecture or open claim.

**You are ready when:** you can explain what the scripts check and what they do not check.

### Module 6: Practice and oral defense (4–6 h)

**Do:**

1. Write answers to all questions in [PRACTICE_QUESTIONS.md](PRACTICE_QUESTIONS.md), Parts A–E.
2. Do the oral questions in Part F with a timer.
3. Ask a teacher or mentor to play a skeptical judge:
   - "Isn't this game already known?"
   - "How do you know the period is 204 for all n, not just the computed values?"
   - "Is your proof symbolic or computer-assisted?"
   - "What is the difference between `r(n)` and a losing starting position?"
   - "You said 'eventually periodic'; why not from the start?"
   - "What did you actually prove that is new?"
4. Practice saying "we do not know" or "that is a conjecture" when appropriate.

**You are ready when:** you can answer each judge question in under two minutes, point to the exact file or proof step, and avoid overclaiming.

## 7. Coding exercises (optional, recommended)

1. **Write a direct solver.**
   Input `k`, `m`, `N`. Use sets of previous removals and the P/N definition.
   Do not use the interval formula. Compare with `verify_examples.py` for small parameters.
2. **Write the interval solver.**
   Use the recurrence from Theorem A. Compare rows and starts with your direct solver for `k = 1, ..., 12` and `m = 0, ..., 4`.
3. **Reproduce the `k = 58` certificate.**
   Find `t`, check the 58-row window, find the bridge, and check the start formula through the bridge.
4. **Build `r(n)` two ways.**
   Build it from the recurrence and from the direct universal solver. Compare through `n = 500`.
5. **Count operations.**
   Instrument both Theorem A solvers and reproduce a few rows of the benchmark on your machine. Explain why your times may differ from the reported times.

## 8. Common mistakes across the whole project

| Mistake | Correct statement |
|---|---|
| "`Q_n` is full iff `A_n = ∅`." | `A_n = ∅` implies full; the converse is false (`D(3,1)`, `n=4`). |
| "`Q_n = ∅` means start `n` is P." | Start `n` is P iff `A_n = ∅`. `Q_n` and `A_n` are different sets. |
| "`r(n) = 1` means start `n` is P." | `r(n) = 1` means `Q_n` is nonempty. The start outcome is separate. |
| "The recurrence holds for every `t`." | It holds for `t ≥ 5`; it fails at `t = 4`. |
| "The period from the row window is the least starting period." | A full-state period can be a multiple of the least starting period (`k = 53`, `A = 54`: `162` vs `54`). |
| "The 21 certificates prove the formula for all `k`." | They prove 21 fixed values `k = 58, ..., 78`; `k = 57` and `k = 79` fail. |
| "The Silver/Gold claims are proved because a file says so." | The repository's later review documents call the endpoint law a conjecture; there is no uniform proof. |
| "Gurvich only studied a different game." | Gurvich 2012, Section 9 uses the same distance rule and printed several formulas as unproved observations. |
| "17/17 checks passed proves an infinite claim." | Finite checks support specific instances; only a proof (such as window + bridge) extends them. |
| "The benchmark proves the interval method is faster in every language." | It measures specific Python implementations on stated parameters. |

## 9. Fair preparation rules for the team

**This package is a learning and verification resource, not a submission package.**

Students must write their own:

- research question and background;
- abstract;
- poster text and layout narrative;
- research plan (if required);
- citations (read the original sources first);
- oral presentation and answers to judges.

Other rules:

- Record all AI assistance in [AI_USE.md](../AI_USE.md) and in any fair-required forms.
- Do not claim that AI-generated text, code, or figures are entirely the team's own work.
- Check the current official rules for your fair (DRSEF and TXSEF) before submission.
- Ask the adult sponsor or fair scientific review committee about any uncertain use.
- Do not invent research logs, student contributions, citations, or experimental results.
- Do not predict or guarantee advancement.

## 10. Difficulty estimate

| Topic | Difficulty for AP Calculus BC students | Reason |
|---|---|---|
| Foundations | Easy to medium | Mostly sets, inequalities, and induction; new vocabulary |
| Theorem A | Medium | One clean intersection argument plus a pigeonhole induction; writing proofs is new |
| Theorem B | Medium | Two induction lemmas and a modular minimality argument; careful state bookkeeping |
| Theorem C | Hard but manageable | Strong induction with several lemmas and exact base cases; many indices |
| Verification | Easy to medium | Python reading; need to explain what a check means |
| Benchmark | Medium | Must interpret counts versus times and avoid overclaiming |

Overall, a team that works steadily should reach a solid understanding in **34–45 hours per student**, with about 30 hours as a minimum for a strong student.
The proofs are short enough for high school students, but they require precise reading and writing.

## 11. Recommended next steps after mastery

1. Reconstruct the proofs in your own notation and compare your version with the guide.
2. Make your own small solver and try to reproduce the benchmark rows.
3. Decide which parts of the original repository (run hierarchy, certificates, literature) you want to study next.
4. If you want to do open research, the honest open problems are listed in [LIMITATIONS.md](LIMITATIONS.md), for example the parameter-uniform template proof or the endpoint law.
   Treat them as research risks, not guaranteed results.
5. Before using any claim in a fair presentation, check its evidence label in [VERIFICATION_REPORT.md](VERIFICATION_REPORT.md) and [EXCLUDED_MATERIAL.md](EXCLUDED_MATERIAL.md).
