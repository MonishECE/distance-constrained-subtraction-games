# Student-led exercises, from basics to proof research

Each of the three researchers should solve and sign off on these independently before referring to an AI-generated explanation in a submission.

1. List the legal moves for `(n=9,s=2)` with `(k=5,m=1)`, and for the unrestricted initial heap n=9. Explain why they differ.
2. Compute `Q_n` and `A_n` for n=0..8 with k=3,m=1 by hand. Compare with `tests/independent_b_audit.py`.
3. Prove the interval theorem without referring to the paper. Test what happens if A_n is empty or its max exceeds min+2m.
4. Explain why a k-row repeated window suffices for **all subsequent rows**, not just the first repeated block.
5. Find an explicit k,m for which the row sequence is full for every n; prove it. Use it to challenge the solver's claimed O(N) bound.
6. Show that three residues have a smaller cyclic period only when they are equally spaced. Apply it to the collapse k=A-1.
7. Derive the universal recursion `r(2a)=1-r(a)`, `r(2a+1)=1-max(r(a),r(a+1))` directly from the midpoint condition.
8. Prove why the maximal zero-run [u,v] maps to the one-run [2u,2v]; check base exceptions and why the converse starts above 10.
9. Read Zhang 2024. Write three concrete differences from D(k,m) and identify one proof technique worth testing.
10. Investigate row membership `A/2∈Q_(p+A/2)` for k=78 versus 79 and k=313 versus 314. Write a falsifiable symbolic inequality and test outside its proposed validity range.

## Four-week mathematical study schedule

- **Week 1:** impartial games and induction, exercises 1–4.
- **Week 2:** finite-state periodicity and certificates, exercises 5–6; rerun independent tests.
- **Week 3:** universal recurrence and doubling, exercises 7–8; verify source proofs line by line.
- **Week 4:** literature novelty comparison and upper-boundary proof attempt, exercises 9–10; record explicit failed approaches and counterexamples.

Individual mastery check: a team member can state every assumption, reproduce core algebra without looking, explain a certificate, and identify precisely what remains conjectural.
