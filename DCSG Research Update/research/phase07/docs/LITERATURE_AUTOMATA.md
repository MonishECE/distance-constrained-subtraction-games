# Literature guide: automatic sequences and game recurrences

Use this guide to study the new automaton result.
Check every source before adding it to a competition submission.

## 1. Allouche and Shallit, Automatic Sequences (2003)

This book explains how a finite automaton can generate a sequence from the digits of its index.
Start with the sections on finite automata, uniform morphisms, and automatic sequences.
Then explain the four transitions in `UNIVERSAL_AUTOMATIC_THEOREM.md`.

Publisher: https://www.cambridge.org/core/books/automatic-sequences/B092437A099192BA22DE4CF638142558
Author page: https://cs.uwaterloo.ca/~shallit/asas.html

## 2. Larsson and Saha, A brief conversation about subtraction games (2024 preprint)

This survey studies ordinary one-heap games with fixed move sets.
It describes how long periods can appear in subtraction-game outcomes.
Use it to understand why a finite-state argument does not always give a useful period length.

Research page: https://arxiv.org/abs/2405.20054

## 3. Shenxing Zhang, On the linearity of the periods of subtraction games (2024)

This paper studies the period when one move size varies.
Its game has a fixed move set for each parameter choice.
Compare that rule with the previous-move restriction in this project.

Journal page: https://doi.org/10.1016/j.tcs.2023.114350

## 4. Miklos and Post, Superpolynomial period lengths (2024)

This paper gives examples with very long periods in ordinary subtraction games.
It is useful background for rigorous period bounds.
Do not claim it studies the same history-dependent rule.

Journal: https://doi.org/10.1007/s00182-024-00911-5

## A reading sequence for the research team

1. Learn binary numerals and how to read a number one digit at a time.
2. Learn what a deterministic finite automaton does.
3. Derive the four transition rules without looking at the answer.
4. Calculate `V(5)`, `V(10)`, `V(20)`, and `V(40)` by hand.
5. Derive the number of mixed states at depth `t`.
6. Prove the formula for `S_t` by induction.
7. Explain why two different block-density limits imply no natural density.
8. Compare this result with the run hierarchy in the existing Theorem C.

**Important limit:** The literature search does not establish novelty. It also does not prove the finite-`k` endpoint conjecture.
