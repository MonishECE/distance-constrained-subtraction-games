# Verified results and figures available for student review

Students must choose, explain, caption, and credit all displayed content themselves.

## Results with an exact evidence path

| Result | Status | Source |
|---|---|---|
| Full-state interval formula and fixed-parameter eventual periodicity | Symbolic proof | `paper/theorems/theorem_A.tex` |
| Window repetition and starting-position bridge | Symbolic lemmas | `paper/theorems/theorem_B.tex` |
| A=86, k=58..78 starting formula | Finite certificates plus induction | `methodology/theorem_B/verify_theorems_ab.py` |
| Universal row recurrence and run hierarchy | Symbolic proof with computational crosschecks | `paper/theorems/theorem_C.tex`, `src/large_scale_checks.py` |
| Twelve certified intervals, 10,323 pairs | Finite certificates plus induction | `src/verify_hierarchy.py`, `src/verify_j13.py`, independent C++ replay |
| Adjacent boundary failures | Explicit counterexamples | `data/certificates/` and hierarchy summaries |
| First positive loss in stated infinite families | Supplement proof; student review needed | `DCSG Research Update/research/phase10/docs/FIRST_LOSS_THEOREM.md` |
| Second and third positive losses in stated families | Supplement proofs; student review needed | `DCSG Research Update/research/phase11/docs/` |
| Upper endpoint formula | **Conjecture only** | `notes/current_findings.tex`; arithmetic audits in Phase 7 |
| Uniform periodic template for all groups | **Open** | `paper/theorems/theorem_C.tex` |

Gurvich 2012 already printed the game rule and four period formulas as unproved observations. Present the contribution as proof and classification work, not first observation.

## Figure assets

- `figures/full_state_k68_p_positions.png`: full-state P-position plot. Regenerate with `python src/full_state_analysis.py plot --k 68 --out figures/full_state_k68_p_positions.png` after installing pinned optional dependencies.
- `DCSG Research Update/research/phase07/figures/fig_01_legal_moves.png` through `fig_09_immediate_periodicity.png`: archived supplemental plots. Use only after checking the generating script and data.
- `DCSG Research Update/research/phase07/figures/generate_figures.py`: source for the six main supplemental plots.
- `data/certificates/regime_hierarchy_certificates.csv` and `regime_hierarchy_j13.csv`: verified sources for parameter-interval tables.

A plot is not a proof. Every displayed figure needs an individual creator/software/year credit and applicable AI disclosure.
