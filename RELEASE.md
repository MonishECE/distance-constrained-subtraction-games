# Release process

## Release candidate `v0.1.0-rc.1`

A release candidate is for review. It is not an official research release and does not imply ISEF eligibility, student authorship approval, license clearance, or mathematical novelty.

Before tagging the exact commit:

1. Run `python -m unittest discover -s tests -v`.
2. Run `python src/verify_package.py` and confirm `python -O src/verify_package.py` fails closed.
3. Run `python src/check_j13_evidence.py`.
4. Recompute all 10,323 witnesses with `src/replay_hierarchy_cpp.cpp` and audit them with `src/audit_hierarchy_replay.py`.
5. Run `python src/a14_fourth_loss_checks.py --out data/certificates/a14_fourth_loss_checks.json` and `python src/m2_small_checks.py --out data/certificates/m2_small_checks.json`; review any diff.
6. Run `python src/evidence_manifest.py --check`.
7. Compile `paper/main.tex` and all four `overleaf/*.tex` documents. Review warnings.
8. Confirm conjectures are labeled, rejected material is quarantined, secrets are absent, and `AI_USE.md` is accurate.
9. Confirm that GitHub Actions succeeded for the exact commit.
10. Record unresolved student decisions in the pull request.

Use GitHub's source-code archives for the tagged commit. Do not commit duplicate ZIP distributions. Include `data/SHA256SUMS.txt`, the test environment, and the commit hash in the release notes.

## Official release gate

Do not publish an official release until all three students confirm:

- mathematical and authorship review;
- individual contributions and AI-use disclosure;
- license terms and rights for code, text, data, and figures;
- ISEF and affiliated-fair compliance;
- the exact tagged evidence and successful CI run.
