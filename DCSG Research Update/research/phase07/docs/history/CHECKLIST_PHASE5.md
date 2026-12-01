# Current research checklist

**Date:** November 19, 2026 (US Central). The explanations aim for
ASD-STE100 Issue 9 clarity. This is not an official compliance claim.

The project separates three types of results:

- **Symbolic proof:** The proof covers every parameter in its stated range.
- **Fixed-parameter certificate:** An exact finite check and mathematical
  induction establish the claim for a specific parameter pair and all heaps.
- **Conjecture:** A proposed formula that is not established for every case.

| Task | Verified status | Remaining work |
|---|---|---|
| 1. Audit A/B/C | Existing proofs inspected and key independent checks completed | Complete second-review of every line of the universal run proof |
| 2. Explain math | Beginner, theorem, and worked-example guides present | Students review and write their own explanations |
| 3. New mathematics | Derived automaton, density result, conditional upper-boundary lemma | Parameter-uniform finite-k theorem **OPEN** |
| 4. Paper | Technical appendices compiled; safe text corrections ready | Apply to original main.tex, regenerate Overleaf, compile original |
| 5. GitHub | Safe edit tool, CI workflow, integration guide | Connected GitHub branch creation blocked by 403 |
| 6. Reproducibility | **All 10,323 certificates independently replayed in C++**; 3,067 Python witnesses agree | Original repository's combined test suite not run here |
| 7. Figures | Eight reproducible figures generated | Students check figure use for competition |
| 8. ISEF materials | Judge preparation and rules discussion | Students write their own submission plan, poster, abstract, and citations |
| 9. Learning roadmap | Reading guide, problems, and examples present | Students independently prove the main claims |
| 10. Change report | Phases retained; source changes and verifier documented | Review changes and merge after team approval |

## Full certificate result

The C++ program independently computed the game rows, exact repeated windows,
and full induction bridges for all 10,323 pairs. Every check passed.

- Earlier ten intervals: 2,583 pairs checked.
- The two `j=13` intervals: 7,740 pairs checked.
- C++ records checked for identity, duplicates, periods, and bridges: 10,323.
- Direct C++ vs Python witness agreement: 3,067 of 3,067 compared.

Evidence: `artifacts/full_hierarchy_cpp_certificates.jsonl` and
`artifacts/full_cpp_replay_audit.json`.

Run `python tests/audit_cpp_replay.py` to check the saved certificate table.
Run `g++` as shown in `docs/REPLAY_CPP.md` to reproduce every game state check.

## Priority work that remains

1. Apply source corrections on a separate Git branch.
2. Run the original repository's combined tests and compile its main paper.
3. Complete the independent formal proof review of the universal run hierarchy.
4. Prove the **uniform** upper-endpoint law and positive parameter intervals.
5. Compare the new mathematics with original source papers for novelty.

Full numerical replay does **not** establish a uniform symbolic theorem.
