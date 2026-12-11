# Repository audit — December 2026

## Reproducible scope

- Initial local commit: `afaab7e91c37863951f707b65137f41289936e69`.
- Remote head incorporated by fast-forward: `596b48bba792939747fe5b68261ee3cb16f11d0f`.
- Working branch: `maintenance/isef-2027-research-audit`.
- Final audit state: resolve with `git rev-parse HEAD` at the reviewed release-candidate tag. The exact hash and publication URLs are reported externally with the pull request.
- Compared with `audits/2026-10-12/distance-subtraction-audit-2026-10-12.md`, `audits/2026-11-07/drift-report.md`, and the current December review request.
- Pre-existing uncommitted edits were preserved and reviewed. No published history was rewritten.

Statuses: **FIXED / OPEN / NOT REPRODUCIBLE / NEEDS STUDENT REVIEW**. “Fixed” means the correction was implemented and tested locally. Remote CI and publication are separate.

## Issue resolution

| Issue | Severity | Affected files and evidence | Correction and verification | Status |
|---|---|---|---|---|
| Theorem D omitted from combined maintained verification | High | `src/verify_hierarchy.py`, `paper/theorems/theorem_C.tex`, PR #3 | A=214,k=170..213 is already in the hierarchy. Endpoint and boundary regressions plus fresh C++ replay passed. A dedicated D-only verifier adds no result. | FIXED. PR disposition remains NEEDS STUDENT REVIEW. |
| Assertions disappear under optimized Python | Critical | Root verifiers, `src/fast_solver.py`, all assert-bearing Phase 7–11 scripts | Ordinary import-time or entry-point guards reject `-O/-OO/PYTHONOPTIMIZE`. Fault injection and 26 test methods pass. | FIXED locally. |
| `verify_package.py` could pass under `python -O` | Critical | `src/verify_package.py` | Normal run passes; optimized run exits nonzero before computation or writes. | FIXED. |
| Full-state generator returned failure flags without failing | High | `src/full_state_analysis.py` | Formula and SG failures now raise. Deliberately corrupted start data is detected. | FIXED. |
| Fast-solver crosscheck could false-PASS under `-O` | High | `src/fast_solver.py` | Added explicit guard and subprocess negative control. | FIXED. |
| Theorem A reported PASS with `period:null` | Medium | `src/verify_theorem_A.py` | Missing repeated window now raises. `--upto 0` regression fails without writing a certificate. | FIXED. |
| JSON CRLF caused Linux false mismatch | High | `src/verify_package.py`, JSON artifacts | JSON compares parsed values. Editable JSON/source normalized to LF. All tracked JSON objects match HEAD semantically. CSV/JSONL bytes were not normalized. | FIXED. |
| j=13 partial final record prevented resume | Medium | `src/verify_j13.py` | Valid unterminated JSON is preserved; only an invalid final fragment is discarded. Malformed interiors, duplicates, and bad metadata fail. | FIXED. |
| Cached j=13 records could replace published evidence | High | `src/verify_j13.py` | Reused and fresh records must exactly match the hash-checked published CSV when it exists. Cached-only reuse without it fails. Actual 7,740-record run crosschecked cleanly. | FIXED. |
| Overlay replay had the same tail-recovery edge case | Medium | Phase 7 `tests/replay_full_hierarchy.py` | Added bounded final-fragment recovery and tests. | FIXED. |
| No real test suite | High | `tests/` | 26 test methods cover rules, hand examples, independent implementations, A–D, boundaries, invalid/corrupt evidence, optimized execution, checkpoints, and reproduction. | FIXED locally. |
| No active root CI | High | `.github/workflows/research-verification.yml` | Push/PR/dispatch workflow tests Python 3.10/3.12 on Ubuntu/Windows, supplements, and full C++ replay. | FIXED configuration; remote result OPEN until GitHub reports success. |
| A/B standalone manuscripts drifted | Medium | `src/sync_manuscripts.py`, `overleaf/theorem_A.tex`, `theorem_B.tex` | Synchronization now covers main and A/B/C; all regenerated. Drift tests cover all four. | FIXED. |
| Missing evidence manifest | Medium | `src/evidence_manifest.py`, `data/SHA256SUMS.txt` | 35 preserved root evidence files hash-check. Synthetic change/missing/extra evidence fails. 382 supplement entries also verify. | FIXED. |
| Raw JSON hashes and permissive parsing caused platform/evidence risks | High | `src/evidence_manifest.py`, `src/verify_package.py`, `src/verify_j13.py` | Manifest hashes canonical JSON; CSV/JSONL stay byte-exact. Shared strict parser rejects duplicate keys and NaN/Infinity. CRLF/LF and value-corruption tests pass. | FIXED. |
| Collapse replay comparison failed open on missing or malformed evidence | High | `src/audit_hierarchy_replay.py` | Requires exactly eight expected witnesses and typed integer replay fields. Missing files, wrong parameters, and Boolean fields now fail regression tests. | FIXED. |
| Phase 8 generated untracked ELF executables | Low | `DCSG Research Update/research/phase08/`, `.gitignore` | Removed generated binaries and ignored the three exact build paths; `git check-ignore` confirms the rules. | FIXED. |
| Runtime fields make historical manifests brittle | Medium | Phase 7–11 reports and manifests | Documented timing-field boundary. Historical runtime report changes from this audit were restored. Manifests regenerated only after tests. | FIXED for the checkpoint; future generators should keep timings outside hashed deterministic certificates. |
| Duplicate replay snapshot | Low | Phase 7 `artifacts/phase7/fresh_full_replay.jsonl` | Confirmed byte-identical to canonical C++ JSONL. Removed 1,002,359 duplicate bytes and updated consumer to accept an optional fresh file. | FIXED. Canonical data retained. |
| `DCSG Research Update` might be redundant | Medium | 197 supplement files | Inspected unique first/second/third-loss proofs, scripts, reports, figures, and certificates. Preserved as archived supplement. | NOT REPRODUCIBLE as a duplication finding. Obsolete publisher retired. |
| Publisher could create another duplicate tree | Low | `DCSG Research Update/HOW_TO_PUBLISH.md`, historical PowerShell | Marked superseded and renamed script `.historical`. Documented actual main commit and release route. | FIXED. |
| Optional dependencies floated | Low | `requirements.txt` | Pinned NumPy 2.2.6 and Matplotlib 3.10.3 for optional figures. Core remains standard-library only. | FIXED. Figure bytes are not promised reproducible across platforms. |
| Unsupported impact/adoption claims | Critical for submission | Former `impact_paper.tex` | Preserved unchanged under `notes/rejected/`. Documented false/unsupported claims and mathematical errors. Excluded from release. | FIXED by quarantine. Any replacement NEEDS STUDENT REVIEW. |
| Legacy author placeholders | Medium | Git history, `CONTRIBUTING.md` | Documented `Independent Aerospace Research Portfolio` and `Your New Username`; no history rewrite. Future local identity uses Rithwik's prior name/email. | FIXED documentation; final identity confirmation NEEDS STUDENT REVIEW. |
| No LICENSE | High for redistribution | `LICENSE_DECISION.md` | No license was assumed. Code, text, data, and figure terms require author/rights approval. | NEEDS STUDENT REVIEW. |
| Vague future commit guidance | Low | `CONTRIBUTING.md` | Require descriptive branch commits and review. Historical messages unchanged. | FIXED. |
| Closest prior art was understated | Critical for originality | `literature/ORIGINALITY_REVIEW.md`, manuscript report | Verified Gurvich's identical rule and four prior formulas, related literature, and OEIS results. | NEEDS STUDENT REVIEW for manuscript/citation rewrite. Comprehensive novelty remains OPEN. |
| Phase 10 final old-child case skipped in exposition | Low | Phase 10 first-loss Markdown/LaTeX | Added explicit v≤4 exclusion. Independent mathematical review found no fatal error. PDF rebuilt. | FIXED. |
| Separate collapses lacked independent C++ coverage | Low | `src/replay_hierarchy_cpp.cpp`, `src/verify_collapses.py`, comparator | Recomputed 10,323 interval cases plus eight collapses. All witnesses matched Python/CSV evidence. | FIXED. |
| A=14,k=13 omitted from known certificates | Medium mathematical coverage | `src/a14_fourth_loss_checks.py`, `notes/A14_FOURTH_LOSS.md` | Independently found full-state period 210=5p, bridge through 222, least start period 14. Three solvers agree. Kept outside the 10,323 count. | FIXED as an additional fixed-k result; manuscript integration NEEDS STUDENT REVIEW. |
| A=14 fourth-loss target unfinished | Mathematical research | `notes/A14_FOURTH_LOSS.md` | Reproduced k=10..13. Added central witnesses and spacing reductions at k=10,12. | FIXED fixed-k computational certificates. Fully symbolic row derivations OPEN. |
| m=2 lacked a separate extension check | Mathematical research | `src/m2_small_checks.py`, `notes/M2_EXTENSION.md` | All 14 scans reproduced; eight fixed-k certificates found. Six cases remain computational only under the bounded search. | FIXED bounded investigation; general theory OPEN. |
| Endpoint law lacks a proof | Mathematical research | `notes/ENDPOINT_LAW_REVIEW.md` | Arithmetic matches nine documented endpoints; six-group transitions pass. Phase 8 adds j=25 endpoint certificates. Interior and uniform transition-row induction remain missing. | OPEN. |
| Manuscript/build consistency | Medium | `paper/MANUSCRIPT_CHANGE_REPORT.md`, `audit/LATEX_BUILD.json` | Tectonic 0.15.0 compiled 19 active standalone documents; 12 fragments inventoried. Rejected impact file failed and was quarantined. Overfull-box/page warnings remain. | FIXED build check; layout and student content revisions OPEN/NEEDS STUDENT REVIEW. |
| AI-use and independence evidence incomplete | Critical for ISEF | `AI_USE.md`, `isef/STUDENT_INDEPENDENCE_CHECKLIST.md` | Confirmed current tool use; identified only evidence-backed historical tool references. Added student-completion fields and oral checks. | NEEDS STUDENT REVIEW. No independence evaluation was fabricated. |
| ISEF 2027 requirements unverified | Critical for compliance | `isef/OFFICIAL_SOURCES.md` and preparation files | Official rules verified: 250-word abstract, AI limits, team/forms, display, judging, dates. Blank templates only; no prohibited submission text. | FIXED source review. Local SRC, continuation, forms, and student materials NEEDS STUDENT REVIEW. |
| No external-review packet | Medium | `audit/EXTERNAL_REVIEW_PACKET.md`, `audit/REVIEWER_CANDIDATES.md` | Added source/build inventory, proof locations, limitations, commands, and official professional profile links. | FIXED preparation. No reviewer contacted or endorsement claimed. |
| PR #3 remains open | Low process | `audit/PR3_CLOSURE_COMMENT_DRAFT.md` | Evidence supports supersession by the hierarchy. No close/comment was posted automatically. | NEEDS STUDENT REVIEW. |
| Release and GitHub publication | Process | `RELEASE.md`, `CITATION.cff` | Versioned candidate `v0.1.0-rc.1` prepared with explicit gates. | OPEN until branch, PR, CI, and release operation succeed. |

## Mathematical review classifications

### 1. Complete symbolic proofs

- Theorem A interval formula, finite memory, and eventual periodicity.
- Theorem B window and bridge lemmas and the cyclic least-period argument.
- Theorem C immediate upper bound, arithmetic collapse, universal row recurrence, and run hierarchy.
- Phase 10 first-loss theorem and Phase 11 second/third-loss theorems, conditional on the earlier theorem chain. Independent review found no fatal error; the Phase 10 exposition was clarified.

### 2. Finite certificates plus valid general arguments

- Theorem B's 21 fixed parameters.
- Twelve hierarchy intervals covering 10,323 fixed pairs.
- Eight separate collapse certificates.
- Additional A=14,k=13 template certificate with full-state displacement 210 and least start period 14.
- A=14 fourth losses at k=10 and k=12, using finite row certificates and the spacing/central-reply reduction.
- Eight m=2 fixed-k certificates in the new bounded study.

### 3. Computational support only

- Six m=2 cases without a witness within four starting-period multiples.
- A=22 seven-entry second-loss table, except the separate symbolic k=15 and k=17 arguments.
- Endpoint values beyond their exact fixed-k certificates, the modulus-six law, and all uniform transition-row claims.
- Affine track-only classifications without residual points.

### 4. No adequate supporting evidence

- A universal m=2 formula.
- Claims of worldwide adoption, external endorsements, or demonstrated practical applications in the rejected impact paper.
- Competition-result predictions in the historical upgrade note.

No reviewed positive theorem was assigned to the “no adequate evidence” class.

## Actual executed checks

- `python -m unittest discover -s tests -v`: **26 methods passed**.
- `python src/verify_package.py`: **PASS**.
- `python -O src/verify_package.py`: **intentional nonzero rejection**.
- `python src/check_j13_evidence.py`: **PASS**.
- `python src/verify_j13.py`: **7,740 checkpoint records crosschecked; CSV reproduced**.
- Fresh C++17 replay: **10,323 interval + 8 collapse tasks passed**. Replay SHA-256: `f1788b9bd975d01fbfd0c2096693cb0394a6f4ebd56f0455c735c006013bda09`.
- Phase 8 under WSL: **PASS**, including both j=25 endpoint certificates. Native Windows phase8 build was not available because `g++` was absent there.
- Phase 9, Phase 10, Phase 11, and selected Phase 7 independent scripts: **PASS**.
- `python src/evidence_manifest.py --check`: **35 files PASS**; supplement manifests: **382 entries PASS**.
- JSON semantic comparison with HEAD: **no differences**.
- Tectonic 0.15.0: **19 compiled, 1 rejected impact document failed, 12 fragments**.

Runtime-only supplement report changes from these tests were restored. The intentional Phase 10 PDF rebuild and new root certificate reports were retained.

## Remaining student and mathematical decisions

1. Select licenses and confirm rights for code, text, data, and figures.
2. Complete AI-use and individual-contribution records; have uncertain historical AI use reviewed.
3. Rewrite manuscript framing and citations independently, with Gurvich as direct prior work.
4. Decide whether to integrate Phase 10/11, A=14,k=13, fourth-loss, and m=2 results.
5. Resolve PR #3 using the prepared evidence-based closure draft.
6. Confirm continuation status, local fair requirements, forms, and all student-written submission materials.
7. Prove `Q_33(10)={9}`, `Q_39(10)={2}`, `Q_44(12)={3}`, and `Q_36(12)={10}` symbolically, then seek a family-0 fourth-loss invariant.
8. Prove or falsify the parameter-uniform transition-row induction and endpoint law.

This audit does not claim remote CI success, a merged PR, an official release, comprehensive mathematical novelty, or ISEF eligibility.
