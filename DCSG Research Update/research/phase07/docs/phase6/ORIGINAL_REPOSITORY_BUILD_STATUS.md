# Original repository build status

**Status: NOT EXECUTED locally.** The original combined test and integrated paper build remain open.

The connected GitHub reader can inspect the original source, but branch creation returned HTTP 403. The local execution container cannot resolve github.com, so a complete Git clone was not available in this environment. The phase-5 overlay is not a copy of the full original repository. Do not claim that `src/verify_package.py`, `src/check_j13_evidence.py`, `src/sync_manuscripts.py --check`, or `paper/main.tex` were executed from the original repository.

## Verified alternative

- Phase-5 independent Python suite: passed 12 of 12 tests.
- Phase-5 independent C++ replay: all 10,323 fixed parameter pairs passed in the saved verification record.
- New Phase-6 universal run proof audit: passed all six symbolic algebra identities, exact base recurrence, and 2,000,000-term check.
- Previous stand-alone research supplements compiled with pdfLaTeX. They are not the original integrated manuscript.

## Exact commands for the original working branch

From a real clone of https://github.com/MonishECE/distance-constrained-subtraction-games:

```sh
git switch -c research/verification-and-clarity
python src/verify_package.py
python src/check_j13_evidence.py
python src/sync_manuscripts.py --check
python tests/run_independent_suite.py
cd paper
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

`src/sync_manuscripts.py --check` must pass before the paper is considered synchronized. Compile twice to resolve LaTeX references. Do not overwrite `main` or replace old certificate data. Preserve the command output in a research log. The original complete tests and paper compilation must be reported as **unverified** until someone executes the commands in a full clone.
