# Audit of the upper-endpoint conjecture

**Status:** OPEN. This note checks arithmetic. It does not prove the game result.

## What the source says

The source is `notes/current_findings.tex`, Section "Equation discovery: a candidate closed form for the upper endpoint".
The original paper certifies whole parameter intervals through `j=13`.
The note reports additional *endpoint probes* for `j=15,17,19,21,23`.
These probes do not certify the interiors of the new intervals.

For odd `j>=7`, the note proposes an upper endpoint `K_j`.
The parameter `A_j` is the second universal-run start:

\[
A_j=\frac{2+8\cdot 2^j}{3}.
\]

The proposed endpoint is

\[
K_j=\begin{cases}
(11\cdot 2^{j+1}+1)/9,&j\equiv1\pmod 6,\\
(11\cdot 2^{j+1}-5)/9,&j\equiv3\pmod 6,\\
(11\cdot 2^{j+1}+7)/9,&j\equiv5\pmod 6.
\end{cases}
\]

The proposed upper deficit is `d_j=A_j-K_j`.
The correction depends on the residue `j mod 6`.

## Separate three levels of evidence

- **Algebra check:** The formula gives the displayed values of `K_j`. This is exact arithmetic.
- **Parameter test:** A finite-window certificate can prove the game formula for one fixed `k`.
- **Uniform proof:** One symbolic proof must cover all `k` in infinitely many proposed intervals.

The first level does not imply the second or third.
The second level does not imply the third.

## Results checked with code

`tests/check_endpoint_conjecture_arithmetic.py` confirms that the proposed formula equals all nine documented values from `j=7` through `j=23`.
The script performs **arithmetic comparison only**.
It does not run the original large-parameter game solver.
It does not certify the reported endpoint probes.

## Proof target

1. Fix an odd parameter `j>=7` and define `A_j`, `k_min`, and candidate `K_j`.
2. Write `Q_n(k,1)` using symbolic interval endpoints.
3. Split `n` into sections that use the same formula.
4. Prove each section using the exact row recurrence.
5. Check the repeated `k`-row window without choosing a numerical `k`.
6. Check the full starting-position bridge.
7. Prove the first failure at `k=K_j+1`.
8. Check whether disconnected valid intervals can occur.

Do not assume the template is monotone in `k`.
A success at the two endpoints does not establish every interior value.

## Important exceptions

The proposed formula does not cover `j=3` or `j=5`.
The source gives different upper-boundary failure mechanisms for those groups.
Do not include these groups in a uniform statement without separate proof.

## Source trail

- Repository: https://github.com/MonishECE/distance-constrained-subtraction-games
- Source research note: `notes/current_findings.tex`
- Exact theorem definitions: `paper/theorems/theorem_C.tex`
- Official statement of the game: `paper/theorems/theorem_A.tex`

**Research question:** Why does the correction repeat with period six in `j`?
The identity `2^6 = 1 (mod 9)` explains the arithmetic residues.
It does not explain why the game should select this proposed `K_j`.
