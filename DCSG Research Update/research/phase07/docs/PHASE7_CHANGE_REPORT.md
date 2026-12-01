# Phase 7 change report

Date: November 19, 2026 (US Central). All prose follows simplified technical English principles where practical.

## Added

- `docs/COMPLETE_RESEARCH_REVIEW_STE100.md`: one current educational review of the game, verified results, limitations, originality, and next work.
- `artifacts/phase7/complete_research_review_STE100.pdf`: rendered educational review document.
- `tests/phase7_consolidated_audit.py`: checks the fresh replay, previous replay, parameter coverage, and a simple exact parameter family.
- `artifacts/phase7/fresh_full_replay.jsonl`: exact 10,323-case C++ witness replay.
- `artifacts/phase7/phase7_audit.json`: machine-readable verification report.
- `docs/PHASE7_CHANGE_REPORT.md`: this log.

## Reran

- Phase 6 suite: all five script groups passed, including 16 checks.
- Fresh independent C++ replay: all 10,323 cases passed in about 13 seconds.
- Fresh replay matched saved Phase 6 witness output byte for byte.
- New direct tests: 68 parameter controls passed. A negative-control game failed the new theorem's assumptions as expected.

## New elementary theorem

For integers `k>=3` and `m>=k-2`, every nonempty initial heap is winning. The first player removes one counter if `n=1`; otherwise the player removes two. No reply can satisfy the distance restriction. This exact result is a solver control, not a claimed research breakthrough.

## Source and authenticity

No original GitHub source was overwritten or deleted. This overlay is not a full clone. The connected GitHub branch creation error remains unresolved. The original `src/verify_package.py` and integrated `paper/main.tex` were not run here. Do not claim otherwise.

## Research still required

The upper-endpoint conjecture and uniform finite-parameter regime theorem remain open. A thorough originality comparison of all exact claims remains incomplete. Student ISEF materials must be written by the team.
