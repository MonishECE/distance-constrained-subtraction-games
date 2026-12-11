# External mathematical and software review packet

## Scope and commit

- Repository: https://github.com/MonishECE/distance-constrained-subtraction-games
- Starting local commit: `afaab7e91c37863951f707b65137f41289936e69`
- Remote head incorporated before edits: `596b48bba792939747fe5b68261ee3cb16f11d0f`
- Working branch: `maintenance/isef-2027-research-audit`
- Exact final commit: record from `git rev-parse HEAD` after review; do not review an unspecified working tree.

## Source and build inventory

- Canonical theorem statements: `paper/theorems/theorem_A.tex`, `theorem_B.tex`, `theorem_C.tex`.
- Integrated manuscript: `paper/main.tex`; synchronized single-file sources: `overleaf/`.
- Core solvers: `methodology/theorem_B/verify_theorems_ab.py`, `src/full_state_analysis.py`, `src/fast_solver.py`.
- Fixed-parameter certifiers: `src/verify_hierarchy.py`, `src/verify_j13.py`, `src/verify_collapses.py`.
- Independent implementation: `src/replay_hierarchy_cpp.cpp` with `src/audit_hierarchy_replay.py`.
- Supplemental first/second/third-loss proofs: `DCSG Research Update/research/phase10/` and `phase11/`.
- Preserved datasets: `data/` and `results/affine/`; exact hashes: `data/SHA256SUMS.txt`.
- Prior-art inventory: `literature/ORIGINALITY_REVIEW.md`.
- Reproduction instructions: `REPRODUCIBILITY.md`.

## Verified theorem statements for review

1. Theorem A gives the exact interval formula for `Q_n` and eventual periodicity for fixed `k,m` — symbolic proof.
2. Theorem B gives the A=86, k=58..78 starting formula — 21 finite certificates plus induction.
3. Theorem C gives the universal row recurrence and closed-form run hierarchy — symbolic proof.
4. Twelve intervals contain 10,323 fixed parameter certificates — finite certificates plus induction, not a uniform theorem.
5. Eight separate collapse certificates and the additional A=14,k=13 certificate are outside that count.
6. Phase 10/11 first-, second-, and third-loss statements are symbolic results conditional on the earlier theorem chain; independent review found no fatal error.
7. Endpoint formulas and a parameter-uniform hierarchy remain conjectural.

## Priority review questions

- Is every induction base and boundary condition sufficient, including small universal rows and transients?
- Does every verifier reject corrupted evidence and optimized-Python false PASS results?
- Does the new A=14,k=13 full-state period-210 witness correctly imply the 42-residue template and least period 14?
- Are the k=10 and k=12 fourth-loss reductions valid uses of the spacing lemma and central row certificates?
- Does Gurvich 2012 contain any additional result that narrows the claimed interval or universal-run contributions?
- Are the m=2 period-multiplier certificates correctly distinguished from a general m=2 law?

## Exact reproduction commands

Minimal:

```sh
python src/verify_package.py
python -m unittest discover -s tests -v
python src/check_j13_evidence.py
```

Complete independent hierarchy replay:

```sh
python src/verify_collapses.py --out data/certificates/collapse_checks.json
g++ -std=c++17 -O3 -Wall -Wextra -pedantic -o /tmp/dcsg_replay src/replay_hierarchy_cpp.cpp
/tmp/dcsg_replay --replace --output /tmp/dcsg_full.jsonl
python src/audit_hierarchy_replay.py /tmp/dcsg_full.jsonl
```

Additional results and evidence integrity:

```sh
python src/a14_fourth_loss_checks.py --out data/certificates/a14_fourth_loss_checks.json
python src/m2_small_checks.py --out data/certificates/m2_small_checks.json
python src/evidence_manifest.py --check
python src/sync_manuscripts.py --check
```

See the supplement commands in `REPRODUCIBILITY.md`. Local results do not substitute for checking the GitHub Actions run for the exact commit.

## Known limitations and negative findings

- The game and four displayed formulas occur in Gurvich 2012 as observations; novelty is limited accordingly.
- The uniform transition-row induction and endpoint law are unresolved.
- A=14,k=10 and k=12 require four explicit row identities for a fully symbolic fourth-loss proof.
- Six m=2 cases lack a witness within four times the candidate starting period and remain computational support only.
- Full affine track catalogs omit 1,467 P-state cells across 21 validations when residual points are excluded.
- `check_j13_evidence.py` is not a complete fresh interior replay; the C++ command supplies that coverage.
- The rejected impact paper contains unsupported adoption claims and is quarantined.
- No license is selected, and student AI-use/authorship fields remain to be completed.
