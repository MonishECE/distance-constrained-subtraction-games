# Safe overlay application instructions

This ZIP is not an exact clone. Do not delete the contents of the existing GitHub repository.

1. Clone your existing repository locally (if not already) and verify you are on the latest `main`:
   `git status` and `git pull --ff-only origin main`.
2. Branch without changing published main: `git switch -c research-audit-2026-11-19`.
3. Copy the ZIP's `docs/`, `tests/`, `figures/`, `.github/`, and `paper/appendices/` into the matching paths. Do **not** copy the overlay's top-level README as a replacement for the existing README; it is the overlay's instructions only. Do **not** overwrite any original certificates or original TeX theorem files.
4. Copy `patches/` for review. Individually run `git apply --check patches/fast_solver_complexity.patch`, etc.; if all are clean, apply them one by one with `git apply PATH`. Review every diff.
5. Run the quick suite:

```
python tests/independent_b_audit.py
python tests/independent_hierarchy_audit.py --extended
python tests/independent_boundary_audit.py
python tests/independent_universal_audit.py
python src/verify_package.py
python src/check_j13_evidence.py
python src/sync_manuscripts.py --check
```

6. From `paper/`, compile canonical `main.tex` with pdflatex twice. Compile this technical supplement separately from `paper/appendices/` using pdflatex twice.
7. Inspect `git diff` and generated files. Do not use `git clean -fdx`, delete data, force-push or replace main. Ask the team to review changes in a PR. Rerun the complete j13 verifier only when resources allow and starting with a fresh checkpoint copy.

**Branch permission:** the connected GitHub app returned HTTP 403 when asked to create the working branch on 2026-11-19. Therefore this overlay has not been pushed.
