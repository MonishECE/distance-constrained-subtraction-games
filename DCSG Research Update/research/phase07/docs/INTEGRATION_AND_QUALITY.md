# Safe integration and quality checks

This file describes a review process. It does not change GitHub.

## Prepare a working branch

1. Clone the original repository from GitHub using a student-authorized account.
2. Create a new branch that is not `main` or `master`.
3. Copy only the overlay's `docs/`, `tests/`, `figures/`, `scripts/`,
   `paper/appendices/`, and `.github/workflows/` into the cloned repository.
4. Keep all original source, certificates, and Git history.
5. Do not overwrite the original root `README.md` with this overlay's README.

## Correct source descriptions

Run the read-only check first:

```sh
python scripts/apply_safe_text_edits.py --root .
```

On a separate, clean working branch, and after review:

```sh
python scripts/apply_safe_text_edits.py --root . --apply
```

The script uses exact text matches. It refuses to write to `main`, refuses to
write to a detached branch, and stops if tracked target files have uncommitted
changes. It changes only explanations and documentation. It does not edit
any theorem formula, solver algorithm, or certificate.

## Run the original code checks

```sh
python src/verify_package.py
python src/check_j13_evidence.py
python src/sync_manuscripts.py --check
python tests/audit_certificate_metadata.py
```

The original combined verifier checks the smaller theorem certificates.
The j13 evidence check verifies hashes, records, endpoints, and boundaries;
it does not rerun every interior case.

To restart the independent complete replay, run:

```sh
python tests/replay_full_hierarchy.py --max-seconds 30
python tests/replay_full_hierarchy.py --status
```

Repeat the first command until `complete` is `true`. The process keeps each
passing witness in a local JSONL checkpoint. Run the command in the repository
root. Do not edit the checkpoint by hand.

## Build the manuscript

After editing canonical `paper/` files, run `python src/sync_manuscripts.py`.
Then run its `--check` option. Compile `paper/main.tex` twice with pdfLaTeX.
The overlay's own proof supplements are not a substitute for this build.

## ISEF rules

The official 2027 rules require independent student work and correct credit.
AI may be a research resource. Students must write their own research plans,
abstracts, posters, and citations.

Rules: https://www.societyforscience.org/isef/international-rules/rules-for-all-projects/
