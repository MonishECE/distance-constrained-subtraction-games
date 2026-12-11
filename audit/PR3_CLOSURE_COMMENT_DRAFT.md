# Draft closure comment for PR #3 — student review required

**Disposition:** The repository evidence supports closing PR #3 as superseded, but this maintenance session did not close it or post the comment.

> The result in this branch is now included in Theorem C's certified hierarchy as `A=214, k=170..213`. See `REGIMES` in `src/verify_hierarchy.py`, the hierarchy table in `paper/theorems/theorem_C.tex`, and `data/certificates/regime_hierarchy_certificates.csv`.
>
> A fresh independent C++17 replay recomputed all 44 witnesses in this range as part of the complete 10,323-pair replay. The k=213 collapse has least starting period 214. The adjacent failures at k=169,n=170 and k=214,n=214 are also regression-tested. The current hierarchy therefore provides the maintained verifier and manuscript integration that this PR lacked.
>
> We recommend closing this PR without merging its older assertion-dependent standalone verifier. The branch and the October 2026 audit remain available as historical evidence. Closing is not a rejection of the mathematical result; it is superseded by the maintained hierarchy implementation.

Evidence paths:

- `src/verify_hierarchy.py:40`
- `paper/theorems/theorem_C.tex:156`
- `tests/test_game_solvers.py` — `test_theorem_d_is_the_a214_hierarchy_regime` and boundary tests
- `src/replay_hierarchy_cpp.cpp` and `src/audit_hierarchy_replay.py`
- `audits/2026-10-12/distance-subtraction-audit-2026-10-12.md`
