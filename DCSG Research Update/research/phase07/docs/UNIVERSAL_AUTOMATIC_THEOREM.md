# A four-state automaton for the universal game

**Proof status:** Exact deduction from the published universal recurrence. A new independent numerical test supports it.
**Originality status:** Not established. Do not claim this theorem is new to the literature.
**Scope:** The universal game `D(infinity,1)`. It does not prove a uniform theorem for finite `k`.

## 1. The known recurrence

Let `r(n)=1` when the universal P-state row `Q_n` is nonempty. Otherwise let `r(n)=0`.
The existing Theorem C proves the equations below for `n>=5`:

\[
r(2n)=1-r(n),\qquad
r(2n+1)=1-\max\{r(n),r(n+1)\}.
\]

The exact initial values are

`r(0)..r(10) = 1,1,1,1,1,0,1,0,1,1,1`.

These values are part of the original theorem and its recurrence. They are not experimental guesses.

## 2. Define the state pair

Set `V(n)=(r(n),r(n+1))`.
The pair has four possible values: `00`, `01`, `10`, `11`.

For each `n>=5`, the recurrence gives two transitions:

\[
F_0(a,b)=(1-a,\ 1-\max(a,b)),
\qquad
F_1(a,b)=(1-\max(a,b),\ 1-b).
\]

Thus `V(2n)=F_0(V(n))` and `V(2n+1)=F_1(V(n))`.

| State | `F_0`: next digit 0 | `F_1`: next digit 1 |
|---|---|---|
| `00` | `11` | `11` |
| `01` | `10` | `00` |
| `10` | `00` | `01` |
| `11` | `00` | `00` |

## 3. The finite automaton statement

**Proposition.** The sequence `(r(n))` is 2-automatic.
A single value `r(n)` can be calculated in `O(log n)` time.

**Proof.** First handle `n<5` with the listed initial values.
For `n>=5`, divide `n` by two repeatedly until its value is one of `5,6,7,8,9`.
Record the removed binary digits.
Each of these five roots has a known state pair `(r(root),r(root+1))`.
Then apply `F_0` and `F_1` for the recorded digits in reverse order.
The transitions produce `V(n)` exactly.
There are four pair states and finitely many initial-root states.
A finite-state machine can read the binary digits of `n` and return `r(n)`.
The number of processed digits is `O(log n)`. This completes the proof.

The evaluator in `tests/independent_automatic_audit.py` uses at most `O(log n)` temporary digits.
A digit-stream implementation can use constant working space after the initial prefix is read.

## 4. A count on dyadic intervals

Define the interval

\[
I_t=\{5\cdot2^t,\ldots,6\cdot2^t-1\}.
\]

It has `2^t` integers. Let `S_t` count the integers `n` in `I_t` with `r(n)=1`.

**Proposition.** For every integer `t>=0`,

\[
S_t=\begin{cases}
(2^{t+1}-2)/3,&t\text{ even},\\
(2^t+1)/3,&t\text{ odd}.
\end{cases}
\]

**Proof.** The pair `V(5)` is `01`. All elements of `I_t` are the descendants of index `5` after `t` binary transitions.
The transition table sends `00` to two `11` states and `11` to two `00` states.
It sends `01` to one `10` and one `00`, and `10` to one `01` and one `00`.
Therefore, exactly one state at each depth is mixed.
This state is `01` when `t` is even, and `10` when `t` is odd.

Let `X_t` be the number of `11` states at depth `t`.
The remaining `2^t-1-X_t` states are `00` states.
Each `00` state produces two `11` states. No other state produces `11`.
Thus

\[
X_0=0,\qquad X_{t+1}=2(2^t-1-X_t).
\]

Direct induction gives

\[
X_t=\begin{cases}
(2^{t+1}-2)/3,&t\text{ even},\\
(2^t-2)/3,&t\text{ odd}.
\end{cases}
\]

A `11` state has first coordinate 1. A `00` state has first coordinate 0.
The unique mixed state has first coordinate 1 exactly when `t` is odd.
Hence `S_t=X_t+(t mod 2)`, which is the displayed formula. This completes the proof.

## 5. The natural density does not exist

**Corollary.** The set `{n>=0 : r(n)=1}` does not have a natural density.

**Proof.** The fraction of ones in `I_t` equals `S_t/2^t`.
For even `t`, this fraction approaches `2/3`.
For odd `t`, it approaches `1/3`.
Suppose the natural density of the full sequence existed and equaled `d`.
The number of ones below `x` would then equal `dx+o(x)`.
Subtract the counts below `5*2^t` and `6*2^t`.
This would force the fraction of ones in `I_t` to approach `d`.
The two different limits give a contradiction. Thus the density does not exist.

## 6. Test evidence

The independent test checks the automaton against the binary recurrence for 250,001 positions.
It also sums the values on 15 dyadic intervals.
A second check follows the four-state count recurrence through depth 128.
All checks passed on November 19, 2026.

**Limit:** These tests verify the implementation. The proofs above establish the mathematical statements.

## 7. How to learn the theorem

Study a binary representation before you study finite automata.
Then learn deterministic state transitions and induction.
Finally, read Allouche and Shallit's *Automatic Sequences: Theory, Applications, Generalizations*.
The book explains how finite automata produce sequences from the digits of an integer.

Source: https://cs.uwaterloo.ca/~shallit/asas.html

**Research question:** Can a similar finite-state model describe parameter-dependent `Q_n(k,1)` for a whole interval of `k`?
This question remains open.
