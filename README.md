# Distance-Constrained Subtraction Games

Research on impartial take-away games in which consecutive removals must differ by more than a fixed distance.

**Authors:** Monish Krishna Bandaru, Rithwik Krishna Gummadi, Santosh Krishna Reddy.

From a heap of size `n`, a move removes `1 ≤ r ≤ min(k,n)` counters. After a previous removal `s`, it must also satisfy `|r−s| > m`. The first move has no previous-removal restriction. A player with no legal move loses.

## Simplified research package

For students and teachers, start with the student-focused package in [`simplified/`](simplified/README.md). It keeps Theorem A as the centerpiece, reduces Theorem B to one supporting application (with all 21 certificates preserved), reduces Theorem C to the universal even-odd recurrence, and moves advanced material to [`simplified/supplementary/`](simplified/supplementary/README.md). It includes a study guide, practice questions, proof dependencies, limitations, an originality review, worked examples, figures, and an independent verifier (`python simplified/verify_examples.py`). Excluded or unproved claims are classified in [`simplified/EXCLUDED_MATERIAL.md`](simplified/EXCLUDED_MATERIAL.md); they are not presented as theorems.

All original research, proofs, data, and certificates below remain unchanged and complete. AI-assisted changes for the simplified branch are recorded in [`AI_USE.md`](AI_USE.md). The simplified branch is `education/theorem-a-first`; `main` is untouched.

## Results and evidence status

| Result | Scope and status |
|---|---|
| Theorem A | Symbolic interval classification of losing full-state rows and eventual P/N periodicity for fixed `k ≥ 1, m ≥ 0` |
| Theorem B | Exact finite certificates plus induction for `m=1, k=58..78`: losing starts satisfy `n mod (2k+88) ∈ {0,86,k+87}` |
| Theorem C | Symbolic universal row recurrence and run hierarchy; twelve certified intervals through `j=13`, covering 10,323 fixed pairs |
| Separate collapses | Eight additional fixed-k certificates outside the 10,323 interval count |
| First/second/third positive losses | Supplemental symbolic results for stated families; students must review before manuscript integration |
| A=14 fourth loss and k=13 collapse | Additional fixed-k computations/certificates in `notes/A14_FOURTH_LOSS.md`; not part of the 10,323 count |
| m=2 extension | Fourteen reproduced scans; eight fixed-k certificates and six computational-only cases under the documented search |
| Endpoint law and uniform regime hierarchy | **Conjectures/open problems**, not proved theorems |

The B/C parameter intervals are proved by exact finite certificates and induction. Adjacent failures establish maximal contiguous intervals, not exclusion of all other parameters. A full-state period can be a multiple of the starting-position period.

**Originality boundary:** Gurvich's 2012 report defines the same distance rule and prints four period formulas later certified here. The contribution candidates are the proofs, full-state classification, universal recurrence, and later certificates—not invention of the game or first observation of those formulas. See `literature/ORIGINALITY_REVIEW.md`.

## Setup and minimal verification

Python 3.10+; no external packages are needed for theorem verification:

```sh
git clone https://github.com/MonishECE/distance-constrained-subtraction-games.git
cd distance-constrained-subtraction-games
python src/verify_package.py
python -m unittest discover -s tests -v
```

The package verifier uses temporary output. It checks independent solvers, A/B and A=54 certificates, manuscript tables, and all standalone manuscript copies. It rejects optimized Python mode rather than allowing assertions to disappear.

Additional checks:

```sh
python src/check_j13_evidence.py
python src/verify_collapses.py --out data/certificates/collapse_checks.json
python src/a14_fourth_loss_checks.py --out data/certificates/a14_fourth_loss_checks.json
python src/m2_small_checks.py --out data/certificates/m2_small_checks.json
python src/evidence_manifest.py --check
python src/sync_manuscripts.py --check
```

For the complete independent C++ replay of all 10,323 interval certificates and eight collapses, see `REPRODUCIBILITY.md`. Local results are not represented as GitHub CI results; check the Actions run for the exact commit.

## Read the research

- `paper/main.tex` — integrated canonical manuscript.
- `paper/theorem_A/main.tex`, `paper/theorem_B/main.tex`, `paper/theorem_C/main.tex` — standalone theorem sources.
- `overleaf/main.tex` and `overleaf/theorem_*.tex` — synchronized single-file options.
- `paper/MANUSCRIPT_CHANGE_REPORT.md` — required student revisions and prior-art corrections.
- `notes/A14_FOURTH_LOSS.md`, `notes/M2_EXTENSION.md`, `notes/ENDPOINT_LAW_REVIEW.md` — current research status.
- `audit/REPOSITORY_AUDIT_2026_12.md` and `audit/TECHNICAL_APPENDIX.md` — audit and machine-generated evidence tables.

Upload a single Overleaf file to a blank project and use pdfLaTeX. The modular sources under `paper/` remain canonical.

## Repository contents

| Path | Contents |
|---|---|
| `src/`, `methodology/` | Solvers, verification, independent C++ replay |
| `tests/` | Unit, integration, corruption, and optimized-mode tests |
| `data/certificates/` | Exact certificates and boundary counterexamples |
| `data/`, `results/affine/` | Preserved numerical evidence and affine limitations |
| `paper/`, `overleaf/` | Canonical and single-file manuscripts |
| `notes/` | Research notes, open problems, and historical planning material |
| `DCSG Research Update/` | Unique archived Phase 7–11 supplements, not a redundant snapshot |
| `audit/`, `audits/` | Current and historical independent reviews |
| `literature/` | Verified prior-art source inventory |
| `isef/` | Blank preparation checklists and official-source links |
| `simplified/` | Student-focused simplified package on branch `education/theorem-a-first` (Theorem A first); original files unchanged |
| `AI_USE.md` | AI-use inventory and student completion fields |

`notes/rejected/` preserves unsupported material as a negative finding; it is not release manuscript content. `LICENSE_DECISION.md` records the license choices still required from the team. `RELEASE.md` defines the release-candidate and official-release gates.

## Verification boundary

Exploratory scans and affine catalogs are computational evidence, not uniform symbolic theorems. Finite-window certificates use exact repeated rows and an explicitly checked starting-position bridge. Numerical evidence is never presented as a substitute for a symbolic proof.
