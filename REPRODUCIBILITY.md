# Reproducibility

Run commands from the repository root. Core verification uses only the Python standard library. Use Python 3.10 or later with assertions enabled. Do not use `-O`, `-OO`, or `PYTHONOPTIMIZE` for the assertion-based verifiers; they reject optimized execution instead of risking a false PASS.

## 1. Clone and install

```sh
git clone https://github.com/MonishECE/distance-constrained-subtraction-games.git
cd distance-constrained-subtraction-games
```

No package installation is needed for theorem verification. For figures only, install the pinned optional dependencies:

```sh
python -m pip install -r requirements.txt
```

## 2. Minimal verification

```sh
python -m unittest tests.test_game_solvers.TheoremCertificateTests.test_theorem_b_representative_certificate -v
python src/verify_package.py
```

The combined verifier regenerates the A/B, A=54, and full-state artifacts in a temporary directory. It checks independent solvers, manuscript tables, synchronization, and standalone source structure. JSON is compared by parsed values; CSV bytes remain exact. It does not recompute the hierarchy or j=13 extension. The evidence manifest likewise hashes canonical JSON values, while CSV and JSONL retain byte-exact hashes.

Confirm that optimized mode fails closed. This command must return nonzero and must not print a final PASS:

```sh
python -O src/verify_package.py
```

## 3. Supported verification suite

```sh
python -m unittest discover -s tests -v
python src/verify_package.py
python src/check_j13_evidence.py
python src/verify_collapses.py --out data/certificates/collapse_checks.json
python src/a14_fourth_loss_checks.py --out data/certificates/a14_fourth_loss_checks.json
python src/m2_small_checks.py --out data/certificates/m2_small_checks.json
python src/evidence_manifest.py --check
python src/sync_manuscripts.py --check
git diff --exit-code -- data/certificates
```

The unit suite covers legal and illegal moves, terminal positions, hand-computed outcomes, initial-heap edges, Theorems A–D, independent implementations, boundaries, invalid inputs, corrupted evidence, checkpoint recovery, optimized execution, and stored-result reproduction.

`check_j13_evidence.py` checks all 7,740 published records structurally and their SHA-256, then freshly certifies endpoints, boundaries, and the j=13 collapse. It does not freshly recompute every interior record. Use the independent C++ replay below for complete fresh coverage.

The collapse command certifies eight cases outside the 10,323 interval count. The A=14 command checks fourth losses and the additional k=13 certificate. The m=2 command reproduces 14 scans and reports which eight fixed-k cases have exact certificates.

## 4. Complete independent hierarchy replay

Linux or WSL:

```sh
g++ -std=c++17 -O3 -Wall -Wextra -pedantic -o /tmp/dcsg_replay src/replay_hierarchy_cpp.cpp
/tmp/dcsg_replay --replace --output /tmp/dcsg_full.jsonl
python src/audit_hierarchy_replay.py /tmp/dcsg_full.jsonl
```

On native Windows, use a C++17 compiler and Windows paths, for example `replay.exe` and `replay.jsonl`. The replay does not read the certificate CSVs to calculate game rows. It recomputes 10,323 interval witnesses and eight separate collapses. The audit compares all interval witnesses with the CSV files and all collapse witnesses with `collapse_checks.json`.

The original C++ scanner has a separate self-test:

```sh
g++ -std=c++17 -O3 src/distance_subtraction_research.cpp -o scanner.exe
scanner.exe self-test
```

Use `./scanner.exe self-test` on Linux/macOS.

## 5. Theorem A and long-running checks

```sh
python src/verify_theorem_A.py
python src/verify_hierarchy.py
python src/large_scale_checks.py
python src/targeted_scans.py
```

Theorem A's default run checks 60 small parameter pairs and requires a repeated-row witness. It fails instead of reporting PASS if the horizon is insufficient.

The hierarchy command freshly certifies the original 2,583 interval pairs and separate collapses through j=11. `large_scale_checks.py` checks the universal recursion through n=20,000 and run formulas and selected templates through n=10^7. `targeted_scans.py` records negative scans and writes runtime fields. These commands update evidence files; review `git diff` afterward.

`python src/verify_j13.py` is the resumable certificate generator. It validates checkpoint structure and recovers an incomplete final JSONL record. For a completely fresh Python recomputation, use a copy without `data/certificates/regime_hierarchy_j13_records.jsonl`; this can take hours. The C++ replay is the maintained full fresh check.

## 6. Supplemental proof checks

Run each command from the stated working directory:

```sh
cd "DCSG Research Update/research/phase10"
python tests/test_first_loss.py
python tests/test_early_strip.py
cd ../phase11
python tests/test_second_loss.py
python tests/test_third_family0.py
```

The Phase 7 independent scripts are under `DCSG Research Update/research/phase07/tests/`. In particular:

```sh
cd "DCSG Research Update/research/phase07"
python tests/independent_universal_audit.py
python tests/independent_automatic_audit.py
python tests/independent_b_audit.py
python tests/independent_boundary_audit.py
python tests/check_endpoint_conjecture_arithmetic.py
python tests/upper_boundary_obstruction_audit.py
python tests/audit_certificate_metadata.py --repo-root ../../..
```

Several supplements write timing fields into their historical reports. Do not interpret a timestamp-only change as a mathematical change. The root evidence manifest covers preserved `data/` and `results/affine/` files, not these historical runtime logs.

## 7. Figures and affine analysis

```sh
python src/full_state_analysis.py plot --k 68 --out figures/full_state_k68_p_positions.png
python src/affine_region_extractor.py batch --k-min 58 --k-max 78 --crosscheck-sg --out results/affine
```

See `AFFINE_ANALYSIS_GUIDE.md`. Track-only affine catalogs are incomplete; residual points are required for the exact finite covers. A plot or finite fit is not a symbolic proof.

After changing canonical manuscripts, run:

```sh
python src/sync_manuscripts.py
python src/sync_manuscripts.py --check
```

This regenerates and checks the main and Theorem A/B/C single-file Overleaf sources.

## 8. LaTeX

With pdfLaTeX, run this command twice from `paper/`:

```sh
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Compile each theorem's `main.tex` from its own folder twice. With Tectonic 0.15.0, an alternative from the repository root is:

```sh
mkdir build
tectonic --outdir build paper/main.tex
tectonic --outdir build overleaf/main.tex
```

The single-file `overleaf/*.tex` documents can be uploaded separately to a blank Overleaf project. The modular sources under `paper/` are canonical.

## 9. Evidence boundaries

The twelve intervals contain 10,323 fixed parameter pairs. Finite-window induction supplies the all-n conclusion for each pair. Adjacent failures establish maximal contiguous intervals, not exclusion of disconnected valid parameters. The additional A=14,k=13 certificate and eight separate collapses are outside that count.

The universal recurrence and run hierarchy have symbolic proofs; numerical scans are supporting checks. The endpoint law, uniform regime hierarchy, global uniqueness, and general m=2 law remain open. Gurvich 2012 limits originality claims; see `literature/ORIGINALITY_REVIEW.md`.

## Tested local environment

The December 2026 maintenance checks used Windows Python 3.12.10, WSL Ubuntu Python 3.14.4 with g++ C++17, and Tectonic 0.15.0. GitHub Actions tests Python 3.10 and 3.12 on Ubuntu and Windows. See the audit for actual results; local PASS results do not prove that a remote CI run succeeded.
