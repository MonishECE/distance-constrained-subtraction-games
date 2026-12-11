# Changelog

## `v0.1.0-rc.1` — release candidate in preparation, 2026-12-11

### Verification and software

- Preserved and completed existing optimized-Python guards; added coverage for the root and research-supplement verification scripts.
- Added independent solver, hand-example, certificate, corruption, checkpoint, and optimized-mode tests.
- Added semantic JSON reproduction, exact CSV checks, and `data/SHA256SUMS.txt` generation/checking.
- Added active Ubuntu/Windows CI for Python 3.10 and 3.12.
- Added a fresh C++17 replay for 10,323 interval certificates and eight separate collapses.
- Fixed Theorem A insufficient-horizon PASS, full-state failure propagation, fast-solver optimized mode, j=13 tail recovery, and checkpoint/published-evidence mismatch handling.
- Synchronized standalone main and Theorem A/B/C manuscripts.

### Mathematics and evidence

- Independently replayed all 10,323 interval certificates and eight separate collapses.
- Added the A=14,k=13 certificate: full-state period 210, candidate period 42, least starting period 14.
- Added fixed-k fourth-loss evidence and central witnesses for A=14,k=10..13.
- Reproduced fourteen m=2 scans and identified eight fixed-k certificates.
- Clarified the Phase 10 small-child case and reviewed the Phase 10/11 symbolic proofs independently.
- Preserved Theorem D within the existing A=214 hierarchy; prepared a student-review closure draft for PR #3.

### Research integrity and documentation

- Documented decisive Gurvich 2012 overlap and verified related literature and OEIS checks.
- Quarantined the unsupported impact paper without deleting its content.
- Removed one byte-identical replay duplicate and retired the obsolete supplement publisher.
- Added AI-use, student independence, official ISEF, presentation-support, external-review, and release-process documents.
- Did not add a license; code/text/data/figure terms require team confirmation.

### Open

- Uniform regime and endpoint-law proofs, symbolic fourth-loss row identities, general m=2 results, comprehensive originality confirmation, license selection, student authorship/AI review, and remote CI/release approval.
