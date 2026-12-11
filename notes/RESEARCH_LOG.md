# Maintenance and mathematical research log

## 2026-12-11 — Theorem A teaching derivation and research roadmap

- Added `notes/theorem-a-derivation.tex` and its compiled PDF. The guide proves Theorem A directly from the move rule: interval formula, finite-memory recurrence, and eventual finite-state periodicity.
- Added `notes/ENDPOINT_RESEARCH_ROADMAP.md`, which separates endpoint failure from full sufficiency, gives prerequisites, source order, an 18-week plan, and residue-class attack strategy.
- These are learning and research-planning materials. They do not change the certified theorem claims or claim a new endpoint theorem.

## 2026-12-10 — inventory and checkpoint

- Starting local commit: `afaab7e91c37863951f707b65137f41289936e69`.
- Incorporated remote `596b48bba792939747fe5b68261ee3cb16f11d0f` by fast-forward on `maintenance/isef-2027-research-audit`.
- Preserved all pre-existing uncommitted edits. The remote supplement contains unique Phase 7–11 research, including the requested A=14 second-loss result; it was not deleted.
- Baseline package verifier passed. Optimized execution rejected with nonzero status. The j=13 evidence audit passed.
- Phase 10/11 first-, second-, and third-loss tests passed. Their timestamp-only report changes were restored.

## 2026-12-10 — independent full replay

- Fresh C++17 computation reproduced all 10,323 interval certificates.
- Fresh output matched the archived independent replay SHA-256: `85f8a7fa70ed3adc501b7adfbee734d3addf7a6c51fa49310480228e970e5397`.
- This validated fixed-k finite premises, not a parameter-uniform hierarchy.

## 2026-12-10 — originality review

- Gurvich 2012 was verified as the same game rule and a source of four prior period observations.
- OEIS found no exact match for the complete universal word or interleaved run starts. The middle subfamily matches A047849; a five-term toothpick-sequence match is accidental and diverges next.
- The unsupported impact document was rejected and preserved under `notes/rejected/`.

## 2026-12-11 — mathematical Goldfish review

- Independent review found no fatal error in Theorems A–C or the Phase 10/11 positive results.
- It independently confirmed the additional A=14,k=13 collapse certificate.
- It identified the Phase 10 small-child exposition gap and missing independent coverage for separate collapses. Both repairs were implemented.
- Theorem D adds no separate result beyond the maintained A=214 hierarchy. PR #3 remains open for student disposition.

## 2026-12-11 — new fixed-k results

- A=14 fourth losses were independently reproduced for k=10..13.
- k=13 has a 13-row window repeated at displacement 210 and a valid start bridge through 222. Its least starting period is 14.
- k=10 and k=12 have fourth-loss reductions using four central row identities. Deriving those identities symbolically is the next small proof target.
- Fourteen m=2 scans reproduced. Eight fixed-k certificates were found; six cases remain computational support only under the bounded search.
- Eight separate collapse certificates were recomputed in Python.
- Phase 8 passed under WSL: first restricted heaps, 20 boundary probes, eight independent ring/full-array comparisons, and exact fixed-k certificates for both j=25 endpoints. The j=25 interior and uniform theorem remain open. Native Windows did not run this script because `g++` was unavailable there.

## 2026-12-11 — extended independent replay

- The C++ certifier was extended to append the eight separate collapses.
- All 10,331 tasks recomputed successfully. The audit initially exposed a comparator omission for family multiplier 11; the comparator was corrected and the comparison rerun successfully.
- Final fresh replay SHA-256: `f1788b9bd975d01fbfd0c2096693cb0394a6f4ebd56f0455c735c006013bda09`.
- Summary fields were checked so 2,583 and 7,740 describe interval counts only.

## Elephant–Goldfish dispositions

| Elephant proposal | Goldfish challenge | Disposition |
|---|---|---|
| Existing optimized-mode guards are enough | Supplement scripts and direct fast-solver checks can still false-PASS | Added guards and negative controls across the supplement |
| A starting period should be the full-state search displacement | A=14,k=13 requires displacement 5p | Added a multiple-period certificate without changing the original dataset |
| All C++ replay coverage was independent | Separate collapses were absent | Appended eight collapses and compared Python witnesses |
| Fourth-loss table is a proof | Table alone is only computation | Added spacing reduction and explicit central row certificates; retained the symbolic obligation |
| Gurvich is only adjacent background | Exact rule and four formulas are prior work | Narrowed originality claims and required student manuscript revision |
| Duplicate replay files aid reproducibility | One fresh output path and a manifest suffice | Removed one duplicate and kept deterministic generation/audit commands |

## Next checkpoint

Run the complete local suite, regenerate and verify manifests, inspect the diff, push the branch, and create a pull request only after all local checks pass. Record the remote run rather than assuming it. License, AI/authorship, PR #3, manuscript revisions, and official release remain student decisions.
