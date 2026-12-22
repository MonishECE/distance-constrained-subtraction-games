# Simplified Research Package: Distance-Constrained Subtraction Games

**Branch:** `education/theorem-a-first` (created from `main`, which was not modified).
**Date:** 22 December 2026.
**Purpose:** a simpler, rigorous, student-friendly research guide and verification package for the original repository.

> **Read this first.** This package is a learning and verification resource, not an official fair submission.
> AI assisted in creating it (see [AI_USE.md](../AI_USE.md)).
> Students must independently reconstruct the proofs and write their own abstract, poster, research plan, and citations.
> No fair advancement is guaranteed.

## 1. The game and the research question

From a heap of `n` counters, a move removes `r` counters with

    1 ≤ r ≤ min(k, n).

After a previous removal `s`, the move must also satisfy

    |r − s| > m,

where `k ≥ 1` is the removal cap and `m ≥ 0` is the distance parameter.
The first move has no previous-removal restriction.
A player with no legal move loses.

The game is written `D(k, m)`.
The **universal game** `D(∞, 1)` has no removal cap: `1 ≤ r ≤ n` and `|r − s| > 1`.

**Main question:** which states and starting heaps are losing, and how do the patterns repeat?

## 2. The three retained results

**Target emphasis (guidance, not a strict page-count rule):**

- **Theorem A: about 50%** — the centerpiece and the largest block of study time.
- **Theorem B: about 20%** — one supporting application.
- **Theorem C: about 30%** — the simplified advanced result.

The Theorem C guide is longer in pages because it contains six proof lemmas and the full base-case computation; the weighting is about research emphasis and study focus, not word count.

| Result | What it says | Evidence type | Main files |
|---|---|---|---|
| **Theorem A** | Define the row `Q_n` of previous removals that make `(n, s)` losing. Every row is empty, full, or one clipping interval: if `A_n ≠ ∅`, then `Q_n = [max(1, max A_n − m), min(k, min A_n + m)]`. If `A_n = ∅`, `Q_n` is full. The next row depends on the last `k` rows (finite memory), so the rows and starting outcomes are eventually periodic. | Symbolic proof | [THEOREM_A.md](THEOREM_A.md) |
| **Theorem B** | For `m = 1` and each `k = 58, ..., 78`, the losing starting heaps are exactly `n mod (2k + 88) ∈ {0, 86, k + 87}`. For the representative `k = 58`, the period is `204`, residues `{0, 86, 145}`, and `204` is the least starting period. Proved by window repetition + starting bridge + exact finite certificates. | Symbolic lemmas + exact finite certificates (`C`) | [THEOREM_B.md](THEOREM_B.md) |
| **Theorem C** | In the universal game, for every `n ≥ 5`, `Q_n = [n − 1, n + 1]` or `∅`. The row indicator `r(n) = 1[Q_n ≠ ∅]` satisfies `r(2t) = 1 − r(t)` and `r(2t + 1) = 1 − max(r(t), r(t + 1))` for `t ≥ 5`, with base values `r(0..9) = 1, 1, 1, 1, 1, 0, 1, 0, 1, 1`. | Symbolic proof | [THEOREM_C.md](THEOREM_C.md) |

**Important cautions:**

- `Q_n` is **not** the starting outcome. Start `n` is P exactly when `A_n = ∅`.
- The universal indicator `r(n) = 1` does **not** mean the start `n` is P.
  In the universal game, the start is P only at `n = 0`.
- A full row does **not** imply `A_n = ∅` (`D(3, 1)`, `n = 4`: `A_4 = {2}`, `Q_4 = {1, 2, 3}`).
- Theorem B is computer-assisted for 21 fixed `k` values, not a uniform symbolic theorem.
  It fails immediately outside the range: `k = 57` at `n = 58`, and `k = 79` at `n = 492`.

## 3. Reading order and time plan

The full plan is in [STUDENT_STUDY_GUIDE.md](STUDENT_STUDY_GUIDE.md).
A short route:

| Step | Read | Time (per student) |
|---|---|---:|
| 1 | This README; [MATHEMATICAL_FOUNDATIONS.md](MATHEMATICAL_FOUNDATIONS.md) | 3–5 h |
| 2 | [THEOREM_A.md](THEOREM_A.md); [WORKED_EXAMPLES.md](WORKED_EXAMPLES.md) Part A | 10–12 h |
| 3 | [THEOREM_B.md](THEOREM_B.md); [WORKED_EXAMPLES.md](WORKED_EXAMPLES.md) Part B | 5–7 h |
| 4 | [THEOREM_C.md](THEOREM_C.md); [WORKED_EXAMPLES.md](WORKED_EXAMPLES.md) Part C | 8–10 h |
| 5 | Verification scripts, benchmark, practice questions, mock defense | 8–10 h |
| **Total** | | **34–45 h** |

Within the original 25–45 hour target.
Do not skip the proofs; the time is mainly for reconstructing them yourself.

## 4. Files in this package

### Required core documents

| File | Contents |
|---|---|
| [README.md](README.md) | This overview |
| [THEOREM_A.md](THEOREM_A.md) | Research question, intuition, definitions, proof of A1/A2/A3, example, significance, limitations, practice |
| [THEOREM_B.md](THEOREM_B.md) | Supporting application: `k = 58` representative, window/bridge lemmas, least starting period, 21 certificates, limitations |
| [THEOREM_C.md](THEOREM_C.md) | Universal row theorem and even-odd recurrence, split into lemmas C1–C6, base cases, indicator-vs-start warning |
| [MATHEMATICAL_FOUNDATIONS.md](MATHEMATICAL_FOUNDATIONS.md) | High-school background: sets, intervals, induction, pigeonhole, residues, game outcomes |
| [WORKED_EXAMPLES.md](WORKED_EXAMPLES.md) | Checked examples for A, B, C (`EX-A1` to `EX-C6`) with a table of verified numbers |
| [STUDENT_STUDY_GUIDE.md](STUDENT_STUDY_GUIDE.md) | Time plan, checkpoints, team roles, common mistakes, fair rules, estimated difficulty |
| [PRACTICE_QUESTIONS.md](PRACTICE_QUESTIONS.md) | Questions with worked answers for A, B, C, proofs, evidence, and oral defense |
| [PROOF_DEPENDENCIES.md](PROOF_DEPENDENCIES.md) | Dependency map, circularity check, missing assumptions, what is not a dependency |
| [ORIGINALITY_REVIEW.md](ORIGINALITY_REVIEW.md) | Gurvich 2012 overlap, related literature, OEIS checks, safe fair claims |
| [LIMITATIONS.md](LIMITATIONS.md) | Limits of each theorem, open problems, historical claim statuses, verification limits |
| [VERIFICATION_REPORT.md](VERIFICATION_REPORT.md) | What was run, actual outputs, errors found and corrected, evidence classes |
| [CHANGELOG.md](CHANGELOG.md) | All changes made for the simplified package on this branch |
| [verify_examples.py](verify_examples.py) | Independent set-based verification script (standard library only) |

### Additional files

| File | Contents |
|---|---|
| [EXCLUDED_MATERIAL.md](EXCLUDED_MATERIAL.md) | Preserved-but-excluded items and honest status (Silver, Gold, endpoint laws, losses, `m = 2`, rejected paper) |
| [supplementary/README.md](supplementary/README.md) | Run hierarchy, 10,323 regime certificates, collapse certificates, advanced results |
| [supplementary/RUN_HIERARCHY.md](supplementary/RUN_HIERARCHY.md) | Exact formulas for all maximal runs of the universal indicator |
| [supplementary/REGIME_CERTIFICATES.md](supplementary/REGIME_CERTIFICATES.md) | Certified intervals, counts, boundaries, and what they do not prove |
| [supplementary/ADVANCED_RESULTS.md](supplementary/ADVANCED_RESULTS.md) | Upper bound, arithmetic collapse, lower/upper boundary results, open problems |
| [benchmark_interval.py](benchmark_interval.py) | Reproducible interval-vs-state-by-state benchmark |
| [benchmarks/interval_benchmark.csv](benchmarks/interval_benchmark.csv) | Measured outputs from the benchmark |
| [make_figures.py](make_figures.py) | Generates the SVG figures from exact data |
| [figures/](figures/) | Seven SVG diagrams used in the theorem guides |

## 5. Quick verification

From the repository root (Python 3.10+; standard library only for core checks):

```sh
python simplified/verify_examples.py
```

It checks:

- the independent direct solver against the Theorem A interval formula for 2,820 `(k, m, n)` cases: `k = 1..8, m = 0..3, n = 0..60` (1,952 cases) and `k = 1..4, m = 0..6, n = 0..30` (868 cases), plus non-full row shape and `2m + 1` size checks;
- key asserted values from every worked-example section A, B, and C;
- boundary failures at `k = 57, n = 58` and `k = 79, n = 492`;
- the `A = 54, k = 53` start-period vs full-state-period example;
- the universal recurrence and shape through `n = 400`, and maximal 1-runs through `n = 170`;
- the indicator-vs-start distinction;
- the 16 worked-example headings in `WORKED_EXAMPLES.md` and the displayed 43-bit `r(0..42)` sequence in `THEOREM_C.md`.

The script asserts the listed values; it does not parse every number in the prose guides.

Run it without `-O` or `-OO`:

```sh
python -O simplified/verify_examples.py
```

This must fail with a message about assertions.
It returns a nonzero exit status by design.

Optional reproducible benchmark:

```sh
python simplified/benchmark_interval.py
```

It writes `simplified/benchmarks/interval_benchmark.csv`.
The benchmark is implementation-specific evidence, not a general complexity theorem.

Figures:

```sh
python simplified/make_figures.py
```

Original repository checks remain available:

```sh
python src/verify_package.py
python -O src/verify_package.py
python src/check_j13_evidence.py
python src/evidence_manifest.py --check
python -m unittest discover -s tests -v
```

See [VERIFICATION_REPORT.md](VERIFICATION_REPORT.md) for the actual results of these commands on this branch.

## 6. Evidence labels used throughout

| Label | Meaning |
|---|---|
| **S** | Complete symbolic proof |
| **C** | Computer-assisted proof: exact finite certificate + valid general induction |
| **O** | Open, conjectural, or unproved |

All computer checks use exact integer arithmetic.
No statistical sampling is used as proof.
Finite checks of examples are supporting evidence, not proofs of universal statements.

## 7. What is excluded from the main scope

Preserved, but not part of the main simplified results:

- Theorem D as a standalone theorem (already inside the `A = 214` fixed-parameter family);
- first, second, third, and fourth losing-heap extensions (conditional or fixed-parameter);
- `m = 2` investigations (bounded scans; 8 fixed-`k` certificates; no general theorem);
- Silver and Gold endpoint claims (unproved uniform claims; historical labels overstated);
- unproved uniform endpoint laws (conjecture; missing parameter-uniform transition-row induction);
- redundant exploratory simulations;
- the rejected impact paper with the false `D(5, 2)`, `s = 3` legal-move example.

Read [EXCLUDED_MATERIAL.md](EXCLUDED_MATERIAL.md) before repeating any claim from those files.
Supplementary material (run hierarchy, 10,323 certificates, advanced boundary results) is in [supplementary/README.md](supplementary/README.md).

## 8. Originality in one paragraph

The game rule is **not new**: Gurvich (2012), Section 9, uses the same `|n' − n''| > m` condition and prints period formulas, including cases matching `A = 86, k = 58, 59`, as computer observations without proofs.
The project's contribution candidates are the exact row interval classification, the universal even-odd recurrence with a complete proof, and rigorous fixed-parameter proofs/certificates (Theorem B and the supplementary range).
The literature search is not exhaustive.
Read [ORIGINALITY_REVIEW.md](ORIGINALITY_REVIEW.md) and cite sources yourself.

## 9. Original research is still available

The complete original research is unchanged on this branch and on `main`:

- [Root README](../README.md) — original results table, setup, and links.
- [paper/main.tex](../paper/main.tex) — integrated manuscript.
- [paper/MANUSCRIPT_CHANGE_REPORT.md](../paper/MANUSCRIPT_CHANGE_REPORT.md) — required revisions and prior-art corrections.
- `paper/theorems/theorem_A.tex`, `theorem_B.tex`, `theorem_C.tex` — theorem sources.
- `tests/`, `src/`, `methodology/`, `data/`, `DCSG Research Update/`, `notes/`, `audit/`, `literature/` — full evidence and history.

**Branch workflow:** changes are committed on `education/theorem-a-first` only.
`main` was not modified, and no merge was made.

## 10. For fair preparation

1. Read [STUDENT_STUDY_GUIDE.md](STUDENT_STUDY_GUIDE.md) and follow the module plan.
2. Reconstruct every proof on paper before presenting it.
3. Write your own abstract, poster, research plan, and citations; check current DRSEF and TXSEF rules.
4. Record AI use honestly in [AI_USE.md](../AI_USE.md) and any fair-required forms.
5. Use [PRACTICE_QUESTIONS.md](PRACTICE_QUESTIONS.md) Part F for mock judge questions.
6. State limitations and open problems before judges ask.
7. Remember: this package supports preparation; it does not guarantee fair advancement.
