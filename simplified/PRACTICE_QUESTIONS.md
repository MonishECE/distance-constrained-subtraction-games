# Practice Questions

These questions help students check their understanding without relying on a memorized proof.
Answer each question in writing first, then compare with the answer.
For numerical answers, verify your work with `python simplified/verify_examples.py` or with your own small solver.

The questions are grouped by theorem.
Part F gives oral-style questions for fair preparation.

---

## Part A: Rules and vocabulary

### A1. Legal removals
In `D(5, 2)` with previous removal `s = 3`, which removals `r` are legal?

**Answer.** None.
The rule requires `1 ≤ r ≤ 5` and `|r − 3| > 2`.
For `r = 1`, `|1 − 3| = 2`, not greater than `2`.
For `r = 5`, `|5 − 3| = 2`, not greater than `2`.
The values `2, 3, 4` are even closer.
So there is no legal removal.
This example also appears in the rejected impact paper with an incorrect claim; see [EXCLUDED_MATERIAL.md](EXCLUDED_MATERIAL.md).

### A2. Legal removals with a heap limit
In `D(7, 1)` with heap `n = 5` and previous removal `s = 4`, which removals `r` are legal?

**Answer.** `r = 1` and `r = 2`.
The candidates are `r = 1, ..., min(7, 5) = 5`.
The condition `|r − 4| > 1` fails for `r = 3, 4, 5` and holds for `r = 1, 2`.

### A3. Why does every game end?
Explain why a play of `D(k, m)` cannot continue forever.

**Answer.** Every legal move removes at least one counter, because `1 ≤ r`.
The heap size starts at `n ≥ 0` and decreases by at least `1` on every move.
So there can be at most `n` moves.
The game cannot have an infinite play and cannot have a draw.

### A4. The empty heap
What are `A_0` and `Q_0` for `D(k, m)`? Explain in words.

**Answer.** `A_0 = ∅`, because there is no legal removal from heap `0`.
`Q_0 = {1, ..., k}`, because `(0, s)` has no legal move for every `s`, so every such state is P.

### A5. P starting positions
Why is the unrestricted start `n` a P-position exactly when `A_n = ∅`?

**Answer.** `A_n` is the set of first removals `r` that leave a P-position `(n − r, r)` to the opponent.
If `A_n` is empty, no first move is winning, so the first player loses (start is P).
If `A_n` is not empty, the first player makes one of those moves and wins (start is N).

### A6. Full row without `A_n = ∅`
Give an example where `Q_n` is full but `A_n` is not empty.

**Answer.** `D(3, 1)` at `n = 4`.
Here `A_4 = {2}`: removing `2` leads to the P-state `(2, 2)` (row `[1,2]`).
For `s = 1, 2, 3`, we have `|2 − s| ≤ 1`, so the move `2` is blocked from every state `(4, s)`.
Thus `Q_4 = {1, 2, 3}` is full.
So "`A_n = ∅` implies full" is true, but "full implies `A_n = ∅`" is false.

---

## Part B: Theorem A

### B1. Apply the interval formula
In `D(5, 1)` at `n = 4`, `A_4 = {2, 4}`. Find `Q_4` using the interval formula.
Then do the same for `n = 5` with `A_5 = {2, 5}`.

**Answer.**
For `n = 4`: the intervals are `[2−1, 2+1] = [1, 3]` and `[4−1, 4+1] = [3, 5]`.
Intersection `{3}`, clipped to `1..5` is `{3}`. So `Q_4 = {3}`.
For `n = 5`: `[1, 3]` and `[4, 6]`; clipping gives `[4, 5]` for the second, and the intersection with `[1, 3]` is empty. So `Q_5 = ∅`.

### B2. A wider distance
In `D(6, 2)` at `n = 4`, the direct solver gives `A_4 = {1, 2, 3, 4}`.
Find `Q_4` from Theorem A1.

**Answer.** `max A_4 = 4`, `min A_4 = 1`, `m = 2`, `k = 6`.
The interval is `[max(1, 4 − 2), min(6, 1 + 2)] = [2, 3]`.
So `Q_4 = {2, 3}`.
Check: `|r − s| ≤ 2` for every `r in {1,2,3,4}` requires `s ≤ 3` from `r=1` and `s ≥ 2` from `r=4`.

### B3. Full row again
In `D(3, 1)` at `n = 4`, `A_4 = {2}`. Find `Q_4`.

**Answer.** `[max(1, 2 − 1), min(3, 2 + 1)] = [1, 3]`, which is the full row `{1, 2, 3}`.
The start `4` is N because `A_4` is not empty.

### B4. When is the row nonempty?
Suppose `A_n = {a, b}` with `a < b`, for a game with parameters `k` and `m`.
Show that `Q_n` is nonempty exactly when `b − a ≤ 2m`.

**Answer.**
The row is `[max(1, b − m), min(k, a + m)] ∩ Z`.
It is nonempty exactly when the lower endpoint is at most the upper endpoint.
Since `b ≤ k` and `m ≥ 0`, we have `b − m ≤ k`; since `a ≥ 1`, `1 ≤ a + m`.
So the only possible obstruction is `b − m > a + m`, which is `b − a > 2m`.
Thus nonempty exactly when `b − a ≤ 2m`.
If nonempty, its size is at most `(a + m) − (b − m) + 1 = 2m + 1 − (b − a) ≤ 2m + 1`.

### B5. Counting windows
For `k = 3`, how many windows of `3` rows exist at most? What does the pigeonhole proof guarantee?

**Answer.** Each row is a subset of a `3`-element set, so there are at most `2^3 = 8` possible rows.
A window has `3` rows, so there are at most `8^3 = 512 = 2^(3²)` possible windows.
Among `513` windows `W_0, ..., W_512`, two must be equal.
That equal pair gives an eventual period for the rows.

### B6. Find a preperiod
Use a small solver or the tables in [WORKED_EXAMPLES.md](WORKED_EXAMPLES.md) to find a repeated window for `D(4, 1)` and for `D(5, 1)`.
State `t`, `p`, and the window.

**Answer.**
`D(4, 1)`: rows repeat with period `4` from `t = 5`; for example `Q_5..Q_8 = Q_9..Q_12`.
`D(5, 1)`: rows repeat with period `6` from `t = 3`; `Q_3..Q_7 = Q_9..Q_13`.
The row sequence of `D(4, 1)` has a nonzero preperiod; `D(5, 1)` also has `t = 3 > 0`.

### B7. Eventual, not pure
For `D(1, 0)`, write the rows and starting outcomes.
Does the starting sequence have period `1` from `n = 0`?

**Answer.**
`Q_n = {1}` for every `n ≥ 0`.
Starts: `start(0) = P`, and `start(n) = N` for every `n ≥ 1`.
The sequence `P, N, N, N, ...` has period `1` from `n = 1`, but not from `n = 0`.
So it is eventually periodic, not purely periodic.

### B8. Full row and empty row
Are the statements "`Q_n` is full" and "`Q_n` is empty" opposites?
Are "`Q_n` is empty" and "start `n` is P" opposites?

**Answer.**
"Full" and "empty" are not opposites, because a row can be neither full nor empty (an interval with fewer than `k` entries).
"`Q_n` is empty" and "start `n` is P" are not opposites either:
`Q_n` lists losing states `(n, s)` with a previous removal, while start `n` is P exactly when `A_n = ∅`.
For example, in `D(5, 1)` at `n = 5`, `Q_5 = ∅` but `A_5 = {2, 5}` is not empty, so start `5` is N.
And in `D(7, 1)` at `n = 8`, `Q_8` is full and start `8` is P.

### B9. What Theorem A does not give
Does Theorem A tell you the least period of `D(58, 1)`? Explain.

**Answer.** No.
Theorem A proves that some repeated window exists and gives a counting bound of at most `2^(k²)` windows.
It does not identify the least period.
For `D(58, 1)`, the least period `204` is proved separately in Theorem B using a specific window and bridge.

### B10. Benchmark interpretation
The benchmark reports that for `m = 1`, `k = 128`, `N = 2000`, the interval method uses `247,872` candidate checks and the state-by-state method uses `13,852,855`.
Explain why the ratio is about `56`, not exactly `128`.

**Answer.**
The state-by-state method stops early when it finds a winning move, so it does not always test all `k` candidates for every `s`.
The interval method scans all `k` candidates once per heap (`N · k` tests, with a small `n < k` correction).
The measured ratio is therefore smaller than `k`, and it grows roughly linearly with `k`.
The exact counts are deterministic for the stated `N`; they are not a universal complexity theorem.

---

## Part C: Theorem B

### C1. Check the residue rule
For `k = 58`, decide whether each start is P or N:
`145`, `204`, `290`, `300`, `408`.

**Answer.** `p = 204`, `R = {0, 86, 145}`.
- `145 mod 204 = 145 in R`: P.
- `204 mod 204 = 0 in R`: P.
- `290 mod 204 = 86 in R`: P.
- `300 mod 204 = 96 not in R`: N.
- `408 mod 204 = 0 in R`: P.

### C2. First losing start after 500
For `k = 58`, what is the first losing heap greater than `500`?

**Answer.** `553`, because `553 mod 204 = 145` and `494` is the previous losing heap (`494 mod 204 = 86`).
The numbers from `495` to `552` have residues outside `{0, 86, 145}`.

### C3. The gaps
For `k = 58`, explain why the gaps between losing starts are `86, 59, 59` repeating.

**Answer.** Within one period of length `204`, the losing residues are `0`, `86`, `145`.
The gaps are `86 − 0 = 86`, `145 − 86 = 59`, and `204 − 145 = 59`.
Here `86 = A`, and `59 = k + 1`.
The next period starts at `204`, so the gap from `145` to `204` is `59`.

### C4. The bridge
For `k = 58`, the window starts at `t = 58` and the period is `p = 204`.
Why must the starting outcomes be checked through `n = 319`?

**Answer.** Starting outcomes repeat with period `p` from `n = t + k = 58 + 58 = 116`.
One full period from `116` ends at `116 + 204 − 1 = 319`.
So checking `0..319` covers the whole prefix and one complete period after the point where periodicity begins.
Lemma B2 then forces the formula for all larger `n`.

### C5. Least period
Prove that `204` is the least starting period for `k = 58`.

**Answer.** The losing residue set is `R = {0, 86, 145}` modulo `204`.
If a shift by `d`, `1 ≤ d ≤ 203`, fixed `R`, it would partition `R` into cycles of length equal to the order of the shift.
There is no fixed residue, and the cycle length divides `|R| = 3`, so the cycle length is `3`.
Then `R` must be `{x, x + 68, x + 136}` because `204/3 = 68`.
Since `0 in R`, `R` would be `{0, 68, 136}`, which is not `{0, 86, 145}`.
Contradiction.
So no smaller positive shift works.

### C6. Boundary failures
For the template `T(k, 86)`:
1. At `k = 57`, what is the first failure and why?
2. At `k = 79`, what is the first failure and why?

**Answer.**
1. `k = 57` gives `p = 2(57) + 86 + 2 = 202`, `R = {0, 86, 144}`.
   At `n = 58`, `58 mod 202 = 58 not in R`, so the template predicts N.
   The exact start `58` is P. First failure: `n = 58`.
2. `k = 79` gives `p = 2(79) + 86 + 2 = 246`, `R = {0, 86, 166}`.
   At `n = 492`, `492 mod 246 = 0 in R`, so the template predicts P.
   The exact start `492` is N. First failure: `n = 492`.

### C7. Different periods
In the supplementary case `k = 53`, `A = 54`, what are the least starting period and the full-state displacement in the certificate?
What does this show?

**Answer.**
The candidate full-state period is `p = 2(53) + 54 + 2 = 162`, with residues `{0, 54, 108}`.
These residues are exactly the multiples of `54`, so the least starting period is `54`.
The certificate uses full-state displacement `162 = 3 × 54` from `t = 0`.
This shows that a full-state period can be a multiple of the least starting period.
A search limited to displacement equal to the least starting period can miss the row window.

### C8. Why is Theorem B computer-assisted?
Could we call Theorem B a single uniform symbolic theorem for all `k`?

**Answer.** No.
The proof verifies a finite window and bridge separately for each of the 21 values `k = 58, ..., 78`.
The finite parts are exact computations, and the induction lemmas B1 and B2 are symbolic.
But there is no symbolic proof that the window and bridge exist for arbitrary `k`, and the constants `86` and `88` are not derived uniformly.
So Theorem B is a family of 21 computer-assisted fixed-parameter proofs, not a uniform symbolic theorem.

### C9. Are the two least periods always equal?
Is the least full-state period always equal to the least starting period?

**Answer.** No.
The `k = 53`, `A = 54` example shows a full-state period of `162` while the least starting period is `54`.
For `k = 58` in Theorem B, both least periods happen to be `204`, and the guide proves the full-state claim using the least-period argument for starts.
The general statement in the original repository is: a full-state period can be a multiple of the starting-position period.

### C10. Reproduce the certificate
Describe the four checks you would run to reproduce the `k = 58` certificate with your own code.

**Answer.**
1. Compute rows `Q_0, ..., Q_319` (or farther) by the exact Theorem A recurrence.
2. Check `Q_(58+i) = Q_(262+i)` for `i = 0, ..., 57`.
3. Compute exact starting outcomes for `n = 0, ..., 319` and check `start(n) = P ⇔ n mod 204 in {0, 86, 145}`.
4. Check that no shift `d = 1, ..., 203` preserves the residue set `{0, 86, 145}` modulo `204`.
The script `verify_examples.py` performs all four checks with a direct solver.

---

## Part D: Theorem C

### D1. Apply the recurrence
Using the base values and the recurrence, compute
`r(11)`, `r(12)`, `r(14)`, `r(22)`, `r(23)`, `r(27)`, `r(42)`.

**Answer.**
- `r(11) = 1 − max(r(5), r(6)) = 1 − max(0, 1) = 0`.
- `r(12) = 1 − r(6) = 1 − 1 = 0`.
- `r(14) = 1 − r(7) = 1 − 0 = 1`.
- `r(22) = 1 − r(11) = 1 − 0 = 1`.
- `r(23) = 1 − max(r(11), r(12)) = 1 − max(0, 0) = 1`.
- `r(27) = 1 − max(r(13), r(14)) = 1 − max(0, 1) = 0`.
- `r(42) = 1 − r(21) = 1 − 0 = 1`.

### D2. Base values
Write the base values `r(0), ..., r(9)` and explain why `Q_0` is not empty.

**Answer.**
`r(0..9) = 1, 1, 1, 1, 1, 0, 1, 0, 1, 1`.
`Q_0 = {1, 2, 3, ...}` because heap `0` has no legal move, so `(0, s)` is P for every positive integer `s`.
Thus `Q_0` is not empty, and `r(0) = 1`.

### D3. Base rows
Write `Q_6`, `Q_7`, `Q_8`, and `Q_9`.

**Answer.**
`Q_6 = {5, 6, 7}`, `Q_7 = ∅`, `Q_8 = {7, 8, 9}`, `Q_9 = {8, 9, 10}`.

### D4. Even step in words
Explain in words why `r(2t) = 1 − r(t)` for `t ≥ 5`.

**Answer.**
For `n = 2t`, the only possible P-reaching removal other than `2t` is `r = t`.
It is available exactly when `r(t) = 1` (the child state after removing `t` is `(t, t)`, which is P exactly when `t in Q_t`).
If `r(t) = 0`, then `A_(2t) = {2t}`, the row is `[2t−1, 2t+1]`, and `r(2t) = 1`.
If `r(t) = 1`, then `A_(2t) = {t, 2t}`; these two removals differ by `t ≥ 5 > 2`, so their blocking intervals do not intersect, the row is empty, and `r(2t) = 0`.
So `r(2t)` is the opposite of `r(t)`.

### D5. Odd step in words
Explain why `r(2t + 1) = 1 − max(r(t), r(t + 1))` for `t ≥ 5`.

**Answer.**
For `n = 2t + 1`, the possible P-reaching removals other than `2t + 1` are `t` and `t + 1`.
They are available when `r(t + 1) = 1` and `r(t) = 1`, respectively.
The row `Q_n` is nonempty only when neither midpoint is available, because any available midpoint differs from `2t + 1` by at least `t ≥ 5 > 2`, which makes the intersection of blocking intervals empty.
Neither midpoint is available exactly when `r(t) = 0` and `r(t + 1) = 0`, which is `max(r(t), r(t + 1)) = 0`.
So `r(2t + 1) = 1` in that case and `0` otherwise, which is `1 − max(r(t), r(t + 1))`.

### D6. Why `t ≥ 5`?
Show that the recurrence fails at `t = 4`.

**Answer.**
`r(4) = 1`, `r(5) = 0`.
The even formula would give `r(8) = 1 − r(4) = 0`, but direct computation gives `r(8) = 1` (`Q_8 = {7, 8, 9}`).
The odd formula would give `r(9) = 1 − max(r(4), r(5)) = 1 − 1 = 0`, but direct computation gives `r(9) = 1` (`Q_9 = {8, 9, 10}`).
The proof uses the shape `Q_j = [j−1, j+1]` or `∅` for child indices `j ≥ 5`; `Q_4 = {3}` is an exception.
So `t ≥ 5` is sharp.

### D7. Indicator vs start outcome
Does `r(6) = 1` mean the start `6` is P?
Compare the universal game, `D(58, 1)`, and `D(5, 1)`.

**Answer.** No.
- Universal game: start `6` is N because the first player can remove all `6` counters.
- `D(58, 1)`: `6 mod 204 = 6` is not in `{0, 86, 145}`, so start `6` is N.
- `D(5, 1)`: start `6` is P (the losing starts are multiples of `6`).
`r(6) = 1` only says that some previous removal makes `(6, s)` P.
The starting outcome depends on `k` and on the full starting rule.

### D8. Universal starting outcomes
Which starting heaps are P in the universal game `D(∞, 1)`? Prove your answer.

**Answer.** Only `n = 0`.
For `n = 0`, there is no legal move, so start `0` is P.
For `n ≥ 1`, the first player removes all `n` counters (`r = n` is legal because `1 ≤ n ≤ n`).
The opponent faces `(0, n)`, which has no legal move and is P.
So the first player wins and start `n` is N.

### D9. Finite starting outcomes for small heaps
In `D(k, 1)`, which starting heaps `n` with `0 ≤ n ≤ k` are P?

**Answer.** Only `n = 0`.
For `1 ≤ n ≤ k`, removing all `n` counters is legal and leaves `(0, n)`, which is P for the opponent.
So start `n` is N.
For `n = 0`, there is no move, so start `0` is P.

### D10. Does Theorem C prove the template?
Does the universal recurrence prove the finite-game template `T(k, A)`?

**Answer.** No.
The recurrence describes the universal row indicator `r(n)`, which says whether `Q_n` is nonempty.
The template `T(k, A)` is a statement about losing starting heaps of the finite game `D(k, 1)` with parameters `k` and `A`.
The link between run starts of `r` and template parameters `A` is a research observation that needs separate proofs.
In the original repository, the 10,323 fixed pairs are proved by finite certificates plus the window and bridge lemmas; a uniform proof is open.
Theorem C by itself does not imply any template.

### D11. Indicator values and starts
What are `r(54)`, `r(86)`, and `r(145)`?
For each, state whether it is a losing start in `D(58, 1)`.

**Answer.**
`r(54) = 1` (54 lies in the run `[54, 58]`); `54 mod 204 = 54`, so start `54` is N in `D(58, 1)`.
`r(86) = 1` (run start); `86 in R`, so start `86` is P.
`r(145) = 1` (in `[118, 170]`); `145 in R`, so start `145` is P.
This again shows `r(n)` alone does not determine the starting outcome.

### D12. Proof check
Which step of the Theorem C proof would fail if we dropped the assumption that `t ≥ 5` and tried to start the induction at `n = 8`?

**Answer.**
Lemma C4 assumes `Q_j = [j−1, j+1]` or `∅` for `5 ≤ j < n`.
For `n = 8 = 2 · 4`, the child index is `4`, where `Q_4 = {3}` is not of that form.
The membership of `r = 4` in `Q_4` is not decided by `|4 − 4| ≤ 1` and `r(4) = 1` alone; direct computation shows `r(8) = 1` while the formula `1 − r(4)` gives `0`.
So the induction cannot start at `n = 8`; the base rows `Q_5, ..., Q_9` must be checked directly.

---

## Part E: Proofs, evidence, and errors

### E1. Classify each statement
Classify as symbolic proof, computer-assisted proof, or open/conjecture:

1. Theorem A interval classification.
2. Theorem B formula for `k = 58`.
3. Theorem C recurrence.
4. The `k = 58, ..., 78` range holds for all `k` in that range.
5. The endpoint law with deficit `d_j = (2^(j+1) + δ_j)/9`.
6. The Silver claim of uniform failure at `K_j + 1` for all `j ≡ 3 (mod 6)`.

**Answer.**
1. Symbolic proof.
2. Computer-assisted fixed-parameter proof (finite certificate + inductive lemmas).
   The statement for the single `k = 58` also uses exact computation.
3. Symbolic proof.
4. The range statement is 21 separate computer-assisted proofs, one per `k`; it is not a single uniform symbolic proof.
5. Open/conjecture; not proved.
6. Unproved claim; only finite local checks for some `j` and fixed endpoint probes exist in the repository. Not a theorem.

### E2. Find the circular step
A student writes: "Assume the recurrence `r(2t) = 1 − r(t)` to prove Lemma C4, and then use Lemma C4 to prove the recurrence."
What is wrong, and how does the actual proof avoid it?

**Answer.**
That argument is circular: it uses the result in its own proof.
The actual proof order is:
C1 universal interval formula → C3 base rows → C4 candidate removals (using the induction hypothesis on the shape of earlier rows only) → C5 even step and C6 odd step → Theorem C by strong induction.
The recurrence is never an assumption in C4.

### E3. Find the false converse
A student claims: "`Q_n` is full if and only if `A_n = ∅`."
Give a counterexample and state the correct implication.

**Answer.**
Counterexample: `D(3, 1)`, `n = 4`.
`A_4 = {2}` is not empty, yet `Q_4 = {1, 2, 3}` is full.
The correct statement is: if `A_n = ∅`, then `Q_n` is full.
The converse is false.

### E4. Find the category error
A student claims: "From `r(1) = 1`, heap `1` is a losing starting position."
What is wrong?

**Answer.**
`r(1) = 1` says that some previous removal `s` makes the state `(1, s)` P.
It does not say that the unrestricted start `1` is P.
In the universal game, the start `1` is N (remove `1` and the opponent has no move).
In `D(58, 1)`, start `1` is also N.
This is the same confusion found in the historical `VERIFICATION_FINDINGS.md` note.

### E5. Evaluate the Silver claim
The historical `SILVER_CLAIM_VERIFICATION.md` says the Silver claim is "VERIFIED AND READY FOR ISEF" and states a uniform failure theorem for every odd `j ≥ 7` with `j ≡ 3 (mod 6)`.
What evidence exists in the repository, and what should a careful student say about this claim?

**Answer.**
The repository contains:
- C++ and Python local-row checks for `j = 7, 9, 11, 13`;
- parameter formulas and arithmetic checks;
- additional endpoint probes for larger `j`: endpoint probes for `j = 15, 17, 19, 21, 23` (endpoints only, not full intervals), and fixed-`k` endpoint certificates for both endpoints at `j = 25`;
- the roadmap and proof sketches for a uniform argument.

It does **not** contain a complete uniform proof of the local-row lemma for all `j`.
The repository's own `notes/ENDPOINT_LAW_REVIEW.md` labels the endpoint law a conjecture, and `FINAL_STATUS.md` says sufficiency is not verified.
So a careful student should say: "The claim is supported by finite checks for several `j` and by a proposed induction strategy, but the uniform theorem is not proved in the repository; we classify it as unproved/conjectural and do not present it as a theorem."
Do not repeat "17/17 checks passed" as if finite checks proved an infinite family.

### E6. Benchmark limits
Would the interval method always be faster for `m = 100`?
What would you need to check before claiming that?

**Answer.**
Not automatically.
The benchmark in this package covers `m = 0, 1, 2` only.
For larger `m`, a non-full row can have up to `2m + 1` entries, so building and storing rows costs more, and the event solver may behave differently.
Before claiming a speedup for `m = 100`, you would need a new benchmark with exact solvers, matching outputs, and measured counts and times over a stated range of `k` and `N`.
The general complexity statement `N k` versus `N k²` candidate tests still applies to the two algorithms as scanning procedures, but the practical wall-clock result for a given `m` is an empirical question.

---

## Part F: Oral-style questions for fair preparation

These questions are for practice in explaining the work in your own words.
Write your own answers; do not memorize these paragraphs.

### F1. The research question
In three minutes, state the game, the main question, and the three retained results.

**Model outline.**
- Define `D(k, m)`: remove `r` with `1 ≤ r ≤ min(k, n)`, and after `s` require `|r − s| > m`; no move loses.
- Question: which states and starting heaps are losing, and how do outcomes repeat?
- Theorem A: each row of losing states `(n, s)` is empty, full, or one interval; the game has finite memory and is eventually periodic.
- Theorem B: for `k = 58, ..., 78` the losing starts follow a three-residue pattern; the representative `k = 58` case has period `204` and residues `0, 86, 145`.
- Theorem C: in the unlimited-move game, the row indicator satisfies the even-odd recurrence for `t ≥ 5` with base values `r(0..9)`.

### F2. Originality
What part of this project is original, and what is prior work?

**Model outline.**
- The game rule itself is prior work: Gurvich 2012, Section 9, uses the same `|n' − n''| > m` condition.
- Gurvich printed several period formulas as unproved computer observations, including cases matching `A = 14, k = 11`; `A = 22, k = 17`; and `A = 86, k = 58, 59` (as reported in the repository literature review).
- Standard P/N recursion, eventual periodicity from finite memory, and Sprague–Grundy values are standard background.
- Our contribution candidates are: the exact row interval classification, the universal even-odd recurrence proved symbolically, and rigorous fixed-parameter proofs/certificates for the 21 `k` values.
- The literature search is not exhaustive; do not say "first ever".

### F3. Why eventual periodicity?
Why must the rows eventually repeat?

**Model outline.**
- Each row is a subset of `{1, ..., k}`, so there are at most `2^k` rows.
- A window is `k` consecutive rows, so there are at most `2^(k²)` windows.
- The next window is determined by the current window.
- Two windows must be equal by the pigeonhole principle; after that the deterministic rule repeats forever.
- The starting outcomes then repeat too, with the same period after a shift of `k`.

### F4. Computer-assisted proof
Why should a judge accept the `k = 58` proof if a computer computed the rows?

**Model outline.**
- The finite part is exact integer computation, not floating point or statistics.
- Three independent solvers agree in the repository: interval recurrence, direct legal-move quantification, and Sprague–Grundy.
- Our simplified verifier has its own direct set solver and reproduces the certificate.
- The finite certificate is combined with two symbolic lemmas: window repetition and the starting bridge. The lemmas, not the computer, extend the finite check to all `n`.
- The period is minimal by a symbolic modular argument.
- The method is honest about its boundary: it is a computer-assisted proof for 21 fixed `k` values, not a uniform symbolic theorem.
- The code itself is an assumption; independent implementations reduce that risk, and a judge should ask to see them.

### F5. What remains open?
Name three open problems or unproved claims.

**Model outline.**
Any three of:
- a parameter-uniform proof of the finite-game template for arbitrary `k`;
- a closed form or proof of the upper endpoint `K_j` / deficits `d_j`;
- exclusion of other valid intervals or other parameter values `A`;
- a proof of the endpoint law and the Silver/Gold claims;
- a general `m = 2` theorem;
- a symbolic proof of the fourth-loss row identities;
- a complete literature search beyond the checked sources.

### F6. If Theorem A is not enough
Suppose a judge says the interval classification is not a large enough contribution by itself.
What second result can you present, and what does it depend on?

**Model outline.**
The simplified Theorem C: the universal even-odd recurrence

    r(2t) = 1 − r(t),
    r(2t + 1) = 1 − max(r(t), r(t + 1))   for t ≥ 5,

with base values `r(0..9)`.
It is proved symbolically by strong induction, has clear base cases and a sharp boundary at `t = 5`, and is independent of Theorem B and the unproved endpoint claims.
It is not merely a reformulation: it gives a fast self-similar rule for the universal indicator and explains the run structure used in the supplementary regime work.

### F7. Why not the Gold claim?
The repository contains files titled `GOLD_CLAIM_README.md` and "complete proof".
Why does the simplified package not present the Gold claim as proved?

**Model outline.**
- The historical Gold file states the sufficiency direction for all `k in [1, K_j]`, but the repository's own later status and review documents say this sufficiency is not verified.
- The finite checks cover selected `j` and selected endpoints, not every interior `k` for every `j`.
- `notes/ENDPOINT_LAW_REVIEW.md` explicitly labels the endpoint law a conjecture and names the missing parameter-uniform transition-row induction.
- A claim is not a theorem because a file calls it "complete".
- The simplified package therefore classifies the endpoint law, Silver claim, and Gold claim as unproved/conjectural and excludes them from its main results.

### F8. Advice for independent study
What should each student do before presenting any result from this package as their own?

**Model outline.**
- Re-derive every lemma on paper without looking at the guide.
- Run `verify_examples.py`, then modify parameters and predict results before running code.
- Write your own solver and compare it with the scripts.
- Read the original sources (Gurvich, Whinihan, Schwenk, Golomb, and the automatic-sequence references) rather than copying this review.
- Write your own abstract, poster, and citations; check fair rules and AI disclosure rules with the adult sponsor.
- Record AI assistance honestly in `AI_USE.md`.
