# Distance-Constrained Subtraction Games — Phase 7 Review Overlay

**Current checkpoint: November 19, 2026 (US Central).**

This is a safe review overlay for the original repository:
https://github.com/MonishECE/distance-constrained-subtraction-games

**This folder is not a replacement Git repository.** It keeps the Phase 6 research files and adds one current, simplified review. No file in GitHub `main` has been modified.

## Read these files first

1. [`docs/COMPLETE_RESEARCH_REVIEW_STE100.md`](docs/COMPLETE_RESEARCH_REVIEW_STE100.md) — full beginner-to-technical explanation of the game, Theorems A–C, evidence, limits, and next proof tasks.
2. [`artifacts/phase7/complete_research_review_STE100.pdf`](artifacts/phase7/complete_research_review_STE100.pdf) — readable PDF copy of the same review.
3. [`docs/CHECKLIST_STATUS.md`](docs/CHECKLIST_STATUS.md) — latest status for each requested task.
4. [`docs/PHASE7_CHANGE_REPORT.md`](docs/PHASE7_CHANGE_REPORT.md) — what changed and what did not.
5. [`docs/INTEGRATION_AND_QUALITY.md`](docs/INTEGRATION_AND_QUALITY.md) — how to integrate approved changes into a separate branch.

## Verified now

- Independent Phase 6 test suite: **16 checks passed** again.
- Fresh independent C++ computation: **10,323/10,323 fixed-parameter certificates passed**.
- Fresh C++ results match the saved Phase 6 witness file byte for byte.
- Immediate full-row periodicity: **10,251** certified finite cases; **72** have a nonzero earliest window offset.
- New elementary control family `k>=3` and `m>=k-2`: exact symbolic proof and **68** direct finite checks.
- Phase 7 metadata audit passed, with a negative control outside the elementary theorem's scope.
- New technical review PDF compiled and rendered for visual inspection.

## Still open

The key open problem is the parameter-uniform upper-endpoint theorem. The complete original repository suite and original integrated paper build are not executed here. The local container cannot access GitHub for a full clone. GitHub connector branch creation previously returned HTTP 403. No main-branch files were changed.

## Reproduce this review

From this overlay root:

```sh
python tests/run_phase6_suite.py
python tests/phase7_consolidated_audit.py

g++ -std=c++17 -O3 -Wall -Wextra -pedantic \
  src/replay_hierarchy_cpp.cpp -o replay_cpp
./replay_cpp --replace --output artifacts/phase7/replay_check.jsonl
```

The C++ program does not read the published certificate CSV. It recomputes game states and proves a stated finite range when combined with the already reviewed induction lemmas. It does not prove the proposed all-group theorem.

For full original-repository commands, read [`docs/phase6/ORIGINAL_REPOSITORY_BUILD_STATUS.md`](docs/phase6/ORIGINAL_REPOSITORY_BUILD_STATUS.md).

## Writing and research integrity

The explanation follows ASD-STE100 Issue 9 principles, with an approximate 80% writing target. No formal ASD-STE100 conformity assessment was performed.

The Elephant–Goldfish method here means two review passes: a source-history review and a fresh independent check. It is not a claim that an external model executed the review.

Follow the official 2027 ISEF rules. Students must write their own research plan, abstract, poster, and citations. Students must document and understand all research contributions and AI help.
