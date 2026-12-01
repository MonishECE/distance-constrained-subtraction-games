# Phase 3 change report — November 19, 2026

## What was added

- `docs/STYLE_ASD_STE100_80.md`: writing rules for future notes.
- `docs/UNIVERSAL_AUTOMATIC_THEOREM.md`: definitions, a four-state table, and exact proofs.
- `docs/AUTOMATON_WORKED_EXAMPLES.md`: a simple learning guide.
- `docs/ENDPOINT_CONJECTURE_AUDIT.md`: precise scope of the open endpoint formula.
- `docs/LITERATURE_AUTOMATA.md`: a checked reading list and learning sequence.
- `tests/independent_automatic_audit.py`: independent recurrence and automaton tests.
- `tests/check_endpoint_conjecture_arithmetic.py`: arithmetic checks only.
- `paper/appendices/universal_automatic_theorem.tex`: standalone formal technical note.
- `figures/generate_automatic_figure.py`: program to draw exact block averages.
- `figures/fig_07_automatic_block_density.png`: output of the program.
- `artifacts/universal_automatic_theorem.pdf`: compiled and rendered proof note.

## What was updated

- `README.md`: new file list and verification commands.
- `docs/CHECKLIST_STATUS.md`: new results and remaining work.
- `docs/RESEARCH_LOG.md`: result, proof, tests, and AI contribution.
- `docs/FIGURES.md`: source and limits of figure 7.
- `.github/workflows/research-audit.yml`: two additional tests.

## What was checked

- All 21 Theorem B finite certificates: pass.
- All 22 sampled hierarchy endpoint certificates: pass.
- All 92 stratified hierarchy certificates (includes endpoints): pass.
- All 20 adjacent boundary counterexamples: pass.
- Universal recurrence for n up to 3000: pass.
- Universal automaton for n up to 250000: pass.
- Four-state dyadic counts through depth 128: pass.
- Endpoint formula arithmetic at nine documented values: pass.
- Standalone LaTeX: compiled in two runs and rendered as two pages.

## What was not changed

- No original theorem files, certificates, datasets, or historical files were replaced.
- No GitHub branch was created or pushed. The connected account previously returned 403.
- No AI-authored ISEF abstract, research plan, or poster was created.

## Limits and remaining work

The new automaton proof is a mathematical consequence of the source recurrence.
It does not prove the candidate finite-parameter endpoint formula.
Literature originality has not been fully established.
The original source suite was not rerun in a complete repository clone.
The full 10,323-pair certificate set has not been independently regenerated.
These items must remain open.

The three student researchers must review each new mathematical argument.
They must document which results they understand and independently reproduce.
They must also acknowledge AI help under the current science fair rules.
