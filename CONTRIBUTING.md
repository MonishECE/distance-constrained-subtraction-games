# Development and authorship guide

## Branches and review

Use a feature branch and pull request. Do not rewrite published history or force-push. Mathematical changes, evidence replacement, deletions, and releases require student review. Use specific commit messages that identify the code, evidence, or documentation changed.

Before a pull request, run:

```sh
python -m unittest discover -s tests -v
python src/verify_package.py
python src/check_j13_evidence.py
python src/evidence_manifest.py --check
python src/sync_manuscripts.py --check
```

Also run the independent C++ replay for certificate-affecting changes. Never claim that GitHub CI passed until its remote run succeeds.

## Commit identities

Set a real, student-approved identity for future commits:

```sh
git config user.name "FULL STUDENT NAME"
git config user.email "VERIFIED STUDENT EMAIL"
```

Named identities visible in history include:

- MonishECE `<monishbandaru15@gmail.com>`;
- Rithwik-Krishna-Gummadi `<gummadi.krishna2010@gmail.com>`;
- Santosh Krishna Reddy `<santoshreddy.kkd@gmail.com>`.

The maintenance branch's local configuration uses Rithwik Krishna Gummadi and the previously recorded email. The student must confirm this before an official release.

Legacy placeholder identities `Independent Aerospace Research Portfolio` and `Your New Username`, both with `aeris.wghs@gmail.com`, remain in historical commits. Their relationship to individual students is not inferred here. History was not rewritten. Commit authorship alone does not establish the extent of AI assistance; complete `AI_USE.md`.

## Evidence edits

Do not change a certificate or mathematical claim silently. Review parsed JSON changes and exact CSV hashes. Preserve negative results. Regenerate `data/SHA256SUMS.txt` only after reviewing all evidence diffs, then require `python src/evidence_manifest.py --check` on a clean checkout.
