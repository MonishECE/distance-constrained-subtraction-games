# Historical upgrade-path note (superseded guidance)

> **Warning, added 11 December 2026:** This is an unreviewed planning document, not approved submission guidance. Its claims that the game is “new” or a “new class” are contradicted by Gurvich 2012. Its competition-level predictions are unsupported and are not official ISEF assessments. Use `literature/ORIGINALITY_REVIEW.md`, `notes/ENDPOINT_LAW_REVIEW.md`, and `isef/OFFICIAL_SOURCES.md` instead. The original text below is preserved for research history.

# Upgrade path: from verified results to a winning paper

## 1. Scope

This note tells you how to raise this project to the level of a winning ISEF paper.
It also gives four project variants. Each variant has a different difficulty.

This note uses ASD-STE100 Simplified Technical English.
Sentences have a maximum of 25 words.
Paragraphs have a maximum of six sentences.
The note uses the active voice.

Two words need a definition here.
"MIT level" means the level of MIT PRIMES, Regeneron STS, or a refereed journal.
This note does not describe an MIT competition.

## 2. What you have now

The repository has a strong base. Table 1 gives the inventory.

| Result | Evidence | Strength |
|---|---|---|
| Theorem A, interval formula for rows | symbolic proof | strong |
| Eventual periodicity for each fixed pair | pigeonhole proof | standard |
| Universal row recursion | strong induction | strong |
| Closed-form run hierarchy | doubling lemma | strong |
| Template and collapse condition | cyclic group proof | strong |
| Certified hierarchy, 10,323 pairs | exact certificates | good |
| Endpoint law for `K_j` | conjecture, 9 matches | promising |
| Uniform regime theorem | none | missing |

The certified layer is unusual for a school project.
Most entries show a pattern.
You show a pattern, a proof machine, and a certificate for each pair.

## 3. Novelty audit

### 3.1 What other people already know

Three facts limit your novelty claim.
You must state all three in your paper.

First, subtraction games are classical.
Every finite subtraction game has an eventually periodic outcome sequence.
Golomb, Guy, and the book *Winning Ways* are the standard sources.

Second, a game can remember the previous move.
Fibonacci Nim does this. Whinihan solved it in 1963.
The losing heaps are exactly the Fibonacci numbers.
Larsson and Rubinstein-Salzedo published the Grundy values in 2016.

Third, two-dimensional subtraction is an active field.
Larsson, Saha, and Yokoo published a 2024 paper in *Theoretical Computer Science*.
They prove row and column periodicity for vector subtraction games.
They conjecture that most two-dimensional rulesets have regular outcomes.

### 3.2 Why your game is different

Fibonacci Nim limits the next move from above.
Your rule removes a band of moves.
The band has width `2m+1`.
A limit from above gives a number-theoretic answer.
A removed band gives a geometric answer.

Theorem A is the proof of this difference.
It says that each row is empty, full, or one interval.
The interval has at most `2m+1` entries.
Therefore the whole game compresses to a binary sequence and a short window.

That theorem is your strongest asset.
It is also the reason your computation is fast.
Most papers in this area cannot prove such a closure property.
Put Theorem A first in the paper.
Currently the paper treats it as a preliminary. That is a mistake.

### 3.3 Your six assets, in rank order

1. **Interval closure (Theorem A).** It is a mechanism, not a computation.
2. **Universal recursion.** The law `r(2m)=1-r(m)` is a rare binary scaling law.
3. **Run hierarchy.** It gives closed forms for every run start and run length.
4. **Collapse theorem.** The template collapses if and only if `k=A-1`, by a three-line proof.
5. **Certified hierarchy.** 10,323 pairs with exact windows, and 9 confirmed endpoints.
6. **Endpoint law.** It is a sharp conjecture with nine matches, and your best chance at a new theorem.

### 3.4 The gap that blocks a win

A judge will ask one question.
"Why does the template hold on a whole interval?"

You cannot answer that question with certificates.
A certificate proves one pair `(k,A)`.
It does not prove a family.
The repository says this itself, in three places.

At ISEF, this gap costs points under Scientific Thought.
At STS, this gap decides the outcome.
You must close it, or you must shrink the claim until it is honest.

## 4. The route to a uniform theorem

### 4.1 A finding from your own data

The hierarchy has exact arithmetic. Table 2 shows it.

| Quantity | Rule | Check |
|---|---|---|
| Run start | `A(j+2) = 4A(j) - 2` | 342, 1366, 5462, 21846 all match |
| Lower endpoint | `kmin(j+2) = 4kmin(j) + 2` | 234, 938, 3754, 15018 all match |
| Upper endpoint | `K(j+2) = 4K(j) - 2 - c(j)` | 313, 1251, 5007, 20025 all match |
| Deficit | `d(j+2) = 4d(j) + c(j)` | 29, 115, 455, 1821 all match |

The correction `c(j)` depends only on `j` modulo six.
Use `c=-1` for `j=1`, `c=-5` for `j=3`, and `c=+1` for `j=5`.

I checked all nine published and probed endpoints.
Every value matches. The whole hierarchy is one affine system with period three.

This is the most important sentence in this note.
It means the hierarchy is not a list.
It is one object with a scaling law.
A scaling law is provable. A list is not.

### 4.2 A false start, and why it matters

Do not claim that validity at `(k,A)` gives validity at `(4k+2, 4A-2)`.
That statement is false at `j=11`.
The naive image of `K=5007` is 20030.
But `k=20026` already fails, at `n=83746`.

This failure is useful. It tells you the truth.
The correction `c(j)` is not a small detail.
It is part of the theorem.
Any proof must carry the correction through the induction.

State this in your paper.
A judge respects a student who reports a failed generalization.

### 4.3 Two proof strategies

**Strategy one: self-similar rows.**
You already proved a doubling lemma for runs of the universal game.
A maximal zero-run doubles to a maximal one-run.
Try to lift that lemma from runs to regimes.
Define a decimation map from rows at scale `4k` to rows at scale `k`.
Prove that the map commutes with the interval recurrence of Theorem A.
Then the template at scale `k` implies the template at scale `4k`.

**Strategy two: normalize the period.**
The period is `p = 2k+A+2`.
Rescale the heap by `p`. The template becomes three points on a circle.
The collapse proof already uses this circle.

Now make one conjecture: the transition rows depend only on the ratios `k/p` and `A/p`. You can test this conjecture on data you already have.
If the conjecture holds, you get a finite automaton with three states.
A finite automaton gives one proof for each residue class of `j`.
That is a uniform theorem for all odd `j`.

Strategy two is the cleaner target.
Strategy one uses a lemma you already have.

### 4.4 The honest fallback

If neither strategy closes, shrink the claim.
Prove the endpoint law for three residue classes by hand.
Publish the certificates as a verified dataset.
A correct smaller theorem beats an incorrect large one.

## 5. Four variants, in order of difficulty

Table 3 gives the summary.
The sections after the table give the detail.

| Variant | Level | New mathematics | Time | Risk |
|---|---|---|---|---|
| V1 | regional fair | none | 2 months | low |
| V2 | ISEF Grand Award | one hand proof | 4 months | medium |
| V3 | STS finalist | infinite theorem | 8 months | high |
| V4 | journal | new framework | 12 months | high |

### 5.1 Variant 1: the clean reproduction

**Claim.** We reproduce and verify a certified classification for 10,323 parameter pairs.

**Why it is new.** It claims no new theorem.

**Work.** Rewrite the paper for one audience. Add one figure. Remove the unsupported impact claims. Fix the two open verification gaps.

**Difficulty.** Low. The code already runs.

**Judge view.** This is a strong regional project and a weak ISEF project.
Judges see reproduction as skill, not as research.
Use this variant only as a first step, or as a software-engineering entry.

**Pass test.** A stranger reproduces every table with one command.

### 5.2 Variant 2: the certified classification

**Claim.** For the game `D(k,1)`, the losing starting positions follow the template for twelve certified intervals.
We prove the interval closure, the collapse condition, and the lower boundary mechanism.
We give exact certificates for every pair.

**Why it is new.** The game is new. Theorem A is a new closure property for this class.
The collapse condition is a new and clean arithmetic result.

**Work.** Lead with Theorem A as the mechanism.
Prove Theorem A, the recursion, and the collapse condition in the main text.
Move the certificates to an appendix with a checksum.
Add a literature section that names Fibonacci Nim and the 2024 vector paper.
Then prove one entire regime by hand. Choose `A=54` and `k=42..53`, because that regime is small.

**Difficulty.** Medium. This is a real theorem, but each step is short.

**Judge view.** This reaches ISEF Grand Award level in Mathematics.
It scores well on Thoroughness and Execution.
It loses points on Creativity, because the pattern came from a scan.

**Pass test.** A mathematician reads the paper and cannot ask "how do you know it holds for `k=50`?".

### 5.3 Variant 3: the infinite theorem

**Claim.** For every odd `j`, the template holds on the whole interval between the two endpoints.
The endpoints obey the modulus-six affine law of Section 4.1.

**Why it is new.** This replaces 10,323 computer checks with one theorem.
No paper in this family does that. The result also predicts new regimes at `j=25` and beyond.

**Work.** Prove the scaling law of Section 4.1.
Use strategy two of Section 4.3.
Verify the prediction at `j=25` with your streaming probe. A match is strong evidence. A mismatch is a result.

**Difficulty.** High. This is graduate-level work.
Expect one failed strategy before a successful strategy.

**Judge view.** This is STS finalist level, and it is publishable in *INTEGERS*.
The paper becomes short and conceptual.
The certificate appendix becomes a footnote.

**Pass test.** The theorem statement has no range restriction.

### 5.4 Variant 4: the new framework

**Claim.** A game with one-move memory and a forbidden band is a new class.
The class has three properties: interval closure, affine period, and a collapse locus.
The class contrasts with threshold memory, where the answer is Zeckendorf.

**Why it is new.** You define the object, not only one instance.
The class connects to the regularity conjecture of Larsson, Saha, and Yokoo.
Your triangular board is a concrete test case for their conjecture.

**Work.** Generalize to `m>=2`. Compute the row width `2m+1` and the period law.
Add Grundy values, not only outcomes.
Show why the fast solver beats the naive bound `2^(k^2)`.
Add one section on complexity, and cite the EXP-completeness result for vector subtraction.

**Difficulty.** Very high. This is a journal paper with three authors.

**Judge view.** Highest ceiling, highest risk.
Do not start here. Grow into it from V3.

**Pass test.** Another group cites your definition, not your numbers.

### 5.5 How to choose

Choose V2 if you have four months and one strong teammate.
Choose V3 if you have a mentor who knows combinatorial game theory.
Choose V4 only after V3 produces a theorem.
Do not choose V1 for ISEF. It cannot win.

## 6. Judge alignment

ISEF uses a 100-point rubric. Table 4 maps your work to it.

| Criterion | Points | What to write |
|---|---|---|
| Research question | 10 | One sentence. Name the gap in the literature. |
| Design and method | 15 | The certificate pipeline, as a method for proofs, not for data. |
| Execution | 20 | The exact commands. The checksums. The failed generalization. |
| Creativity and impact | 20 | The closure mechanism. The scaling law. The prediction at `j=25`. |
| Presentation | 10 | One figure. One table. No more. |
| Interview | 25 | Own every line. Know the two open problems. |

Three rules follow from this table.

First, creativity is 20 points and it comes from mechanism, not volume.
One closure theorem beats 10,323 certificates in that column.

Second, execution is 20 points and it comes from honesty.
Report the failed doubling. Report the uncertified lower endpoints.

Third, the interview is 25 points and it is the largest single item.
You must explain why `k=A-1` collapses the period, without notes.

For calibration, study two winners.
The 2026 STS first prize went to a computational pure-mathematics project.
The student enumerated a class and proved the enumeration complete.
The 2025 ISEF Mathematics first award went to a game-theory project.
Both combined computation with a definitive statement.

## 7. Integrity risk

The file `impact_paper.tex` contains claims that you cannot support.
Examples: "forked and starred over 120 times", "used in three European universities", and "cited in several reproducibility guides".
The file also lists citations that do not exist in the repository.
This file is a disqualification risk in a competition.

Do not submit it. Do not quote it. Delete it or rewrite it.
Replace claims of impact with claims of method.
A judge can check a repository in one minute.

## 8. Work order

Do these steps in this order. Each step makes the next step easier.

1. Remove or rewrite `impact_paper.tex`. Do this first.
2. Move Theorem A to the front of the paper. Rewrite the introduction around it.
3. Add a literature section. Name Fibonacci Nim, Whinihan, and the 2024 vector paper.
4. Prove one small regime by hand (`A=54`).
5. State the modulus-six scaling law. Report the `j=11` failure of the naive form.
6. Attempt strategy two of Section 4.3 for two weeks. Keep notes.
7. Run the `j=25` prediction. Record the result, whatever it is.
8. Rewrite the abstract in plain language. Use one sentence per result.

## 9. Verification of this note

I checked the arithmetic of Section 4.1 against the published values.
The values are `A`, `kmin`, `K`, and `d` for `j=7,9,11,13,15,17,19,21,23`.
All nine rows satisfy all four rules.
I also checked both exceptions.
The `j=3` and `j=5` rows break the deficit rule, as the repository states.

I checked the novelty audit against three sources.
The sources are Whinihan (1963) on Fibonacci Nim, Larsson and Rubinstein-Salzedo (2016) on Grundy values, and Larsson, Saha, and Yokoo (2024) on two-dimensional subtraction.

I did not prove the endpoint law.
I did not run the `j=25` probe.
Both remain open, and this note says so.
