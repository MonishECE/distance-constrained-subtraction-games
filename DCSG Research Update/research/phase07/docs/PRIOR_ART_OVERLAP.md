# Prior research overlap: Gurvich (2012)

**Status:** Source comparison and independent finite tests completed on 2026-11-19.
**Originality:** The game rule is **not new**. The full parameter-regime proof and its priority relative to all published work remain under review.
**Audience:** The three student researchers and their research mentor.

## 1. The important source

Vladimir Gurvich wrote *On Repetition-free Subtraction Games and Vile-dopey Integers* (RUTCOR Research Report RRR 1-2012, January 2012). A readable transcription is available at:

https://paperzz.com/doc/7785513/on-the-repetition-free-subtraction-games-and-vile-dopey

The report studies a no-repeat removal game. Section 9 also introduces a minimum-distance restriction on two consecutive removals. It gives computational examples for `m=1,2,3,4`. These examples include some of the same sequences as this repository.

**Important notation:** The report initially describes legal removals as `1..K-1`. Our project uses `1..k`. Thus, `K=k+1` for that rule. The report's later `P_k` experimental tables need a careful, page-by-page notation check. Do not silently apply a parameter shift to those tables. The observed sequences below match our **maximum-move value** as shown.

## 2. Exact shared data

The following finite prefixes match the displayed 2012 examples. Both our direct solver and our event-driven solver confirm the values.

| Our game | Losing start sequence shown in the 2012 report | Check |
|---|---|---|
| `D(5,0)` | `0,7,13,20,26,33,39,...` | Matched first 7 |
| `D(7,0)` | `0,9,17,25,34,42,50,...` | Matched first 7 |
| `D(57,1)` | `0,58,187,245,303,361,...` | Matched first 6 |
| `D(58,1)` | `0,86,145,204,...` | Matched first 4 |
| `D(59,1)` | `0,86,146,206,...` | Matched first 4 |

The report prints periodic-looking expressions for `k=57,58,59`. This means Theorem B must **not** claim its `k=58,59` residue patterns were first observed by this team.

The mathematical contribution that remains defensible is the finite-certificate **proof** for the stated parameter values, the exact full-state structure, and further certified regimes, subject to a wider originality review.

## 3. A concrete counterexample to a printed experimental formula

The 2012 report displays a candidate expression at `k=57`, `m=1` with period `361` and residues `{0,58,187,245,303}`. It also warns that these computational patterns do not have accurate proofs.

The candidate expression predicts that `n=419` is losing, since:

```
419 = 361 + 58.
```

The exact game recurrence gives a different result:

```
Q_390 = {28,29,30}.
A_419 = {29}.
```

Remove `29` counters from `419`. This leaves heap `390` and prior removal `29`. That state is losing because `29` belongs to `Q_390`. Thus `419` is **winning** from an unrestricted start.

Two independent implementations agree on each state through `n=419`. The test file is `tests/prior_art_overlap_audit.py`.

**Interpretation:** This is a counterexample to an *experimental extrapolation*. It is not a counterexample to Gurvich's proved theorems.

## 4. The m=0 theorem is already known

Gurvich proves that, when the maximum-removal-plus-one parameter `K` has an even 2-adic valuation, the losing starts are the multiples of `K`.

In our notation, set `K=k+1`. Then a known consequence is:

```
if v_2(k+1) is even, P(n) iff n is divisible by k+1,
for D(k,0) under normal play.
```

For even `k`, `k+1` is odd, so `v_2(k+1)=0` and this theorem applies. The familiar complementary-move strategy gives a short special-case proof. This is an educational baseline. **Do not claim it as a new discovery.**

## 5. What to change in the main manuscript

1. Replace “the no-repetition variant is only adjacent literature.” The 2012 report covers the exact generalized move rule.
2. Credit the `k=58,59` observations to prior work. Say clearly that the team established **new certificates or proofs**, not the first numeric examples.
3. Add a short “difference from Gurvich (2012)” comparison before Theorem B.
4. State that the 2012 experimental `k=57` expression can fail at `n=419`. Label this a finite corrected observation.
5. Keep `K_j` formulas and the generalized symbolic regime theorem as **open**.
6. Use the report's institutional bibliographic information. Verify its original typeset copy before submitting a final reference.
7. Keep a record of which students discovered, checked, and independently proved each result.

## 6. What we still do not know

We have not checked every paper that cites Gurvich (2012). We have not proved the infinite `m=1` upper-endpoint formula. A direct scan of the 2012 report is not a complete novelty search.

**Student action:** Read sections on the `m=0` theorem and the `m=1` experiments. Explain the rule with your own words. Then repeat the `k=57,n=419` check by hand for a small example and by code for the full case.
