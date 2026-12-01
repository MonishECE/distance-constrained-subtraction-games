# Research lab notebook — continuation template

## 2026-11-19 external audit checkpoint

**Inputs inspected:** canonical A/B/C TeX source, repository README, current_findings note, fast_solver, hierarchy certifier, j13 evidence check, original metadata and the earlier independent audit ZIP.

**Independent exact checks:** original prior Theorem B script rerun: 72 small combinations, 21 exact B certificates, two boundary failures. New event-driven checker: 72 direct crosschecks and 22 endpoint certificates representing all 12 published intervals, plus 20 adjacent first-failure counterexamples (the larger ten intervals). No original full suite nor full 10,323 pair regeneration has been performed in this overlay.

**Mathematical findings:** tightened finite-state row bound; identified an unconditional O(N) complexity claim contradicted by m>=k-1; derived a simple special-parameter family. None is currently claimed original.

**Open proof work:** parameter-uniform symbolic regime theorem; general upper endpoint law K_j; global exclusion; comprehensive originality proof.

## New entries

For each session write: exact question; definitions/assumptions; analytical attempt; computed cases including boundaries; negative evidence; independent crosscheck; tentative status; name(s), date and external/AI assistance. Never erase failed attempts—label them as such.


## 2026-11-19: binary automaton extension (AI-assisted)

**Question:** Can the universal recurrence be evaluated without calculating all earlier rows?

**Method:** Combine two adjacent outputs into the four-state pair `V(n)`.
Use the binary transitions to calculate `r(n)` in logarithmic time.
Use the same transitions to count nonempty rows on dyadic blocks.

**Result:** A symbolic proof gives 2-automaticity and an exact block-count formula.
The block counts imply that the universal sequence has no natural density.

**Tests:** A new independent Python test passed for 250,001 values.
It also passed 15 direct block counts and 129 state-count levels.

**Limits:** The result follows from the original universal recurrence.
Its novelty is not established. It does not prove the conjectured finite-k endpoints.

**Writing method:** General notes use ASD-STE100 principles with an 80% style target.
This is not a formal standards audit.

**Additional independent check:** Nine parameter values per nontrivial interval and two singleton intervals. All 92 exact fixed-parameter window and bridge checks passed.

## 2026-11-19: Prior art and upper-boundary audit

- Read Gurvich's 2012 RUTCOR report. It studies the same generalized consecutive-removal rule and prints earlier `m=1` examples. Corrected the novelty status.
- Confirmed matching finite prefixes for five prior examples. Found a finite counterexample to a `k=57` experimental period: at `n=419`, removal `29` reaches losing state `(390,29)`. Two solvers agree.
- Read all 10,323 published original certificate records using connected GitHub. Checked complete parameter coverage, uniqueness, period fields, bridge fields, and proposed least-period fields. No metadata errors found. These checks did not rerun all game states.
- Proved a conditional upper-obstruction lemma: if `A/2` lies in row `Q_(p+A/2)`, the predicted losing start at `p+A` is actually winning.
- Checked the `j=7,9,11,13` upper thresholds at `k=K` and `k=K+1`. Found the same two-level disappearing-blocker mechanism in eight independent finite computations. Uniform proof remains open.
- All work is additive. No changes were pushed to the repository main branch.

## 2026-11-19: Phase 5, full independent fixed-parameter replay

**Question:** Can we reproduce every published fixed-parameter proof without
using the original certificate CSV as a trusted answer?

**Method:** We wrote a separate C++17 event-driven solver. It computes the
full recurrence, finds exact repeated `k`-row windows, and verifies the
starting-position bridge. A rolling hash only finds candidates. Every
candidate window is compared exactly.

**Result:** All 10,323 finite parameter pairs passed. The older 2,583 pairs
ran in about 0.79 seconds, and the j=13 extension of 7,740 pairs ran in about
11.98 seconds in this container. The data are saved in
`artifacts/full_hierarchy_cpp_certificates.jsonl`.

**Cross-check:** A separate Python solver produced matching periods, window
starts, and bridge endpoints for 3,067 pairs. No differences were found.

**Limit:** The exact finite certificates imply the infinite-heap result for
each *listed fixed parameter pair*. They do not prove a uniform theorem for
all odd j. The original repository's own combined test suite and canonical
main-paper build remain unexecuted in this overlay.

**Documentation:** A safe source-edit tool now corrects the Gurvich prior-art
description, the duplicate compile instructions, and a runtime claim. It
refuses to write to the default branch. No GitHub main-branch change occurred.

**Originality:** Gurvich (2012) already listed the k=58 and k=59 numerical
patterns. A full originality review of the extension remains open.
