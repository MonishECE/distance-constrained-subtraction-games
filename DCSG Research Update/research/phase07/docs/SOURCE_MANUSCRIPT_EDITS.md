# Proposed minimal manuscript corrections

**Status:** Review instructions. No write to the GitHub main branch occurred.

## `paper/main.tex`

In the research-context paragraph, find the sentence that says earlier repetition-free games are only “an adjacent literature thread”. Replace its meaning with the following factual points in the students' own words:

- Gurvich (2012) studied the same previous-move distance restriction.
- The 2012 report printed selected `m=1` experimental P-position sequences, including the examples at `k=58` and `k=59`.
- The team's claim is exact full-state structure, finite-window proof for reported parameters, and extensions. It is **not** first observation of every reported pattern.

Add a section after the opening context with a side-by-side rule comparison. Avoid copying the 2012 report's explanations.

## `paper/theorems/theorem_B.tex`

Keep the existing finite-window theorem, its 21 witnesses, the bridge lemma, and the least-period argument. Add a brief attribution before the theorem: early instances of this residue pattern were reported computationally by Gurvich (2012). State that the manuscript's contribution is a rigorous certificate plus induction for every `k` in `[58,78]`.

## `paper/theorems/theorem_C.tex`

Do not write that the no-repetition work is unrelated. The model is directly related. Keep the `K_j` and general regime claims open. Add the status table from `docs/NOVELTY_AND_PROOF_STATUS.md` as a reviewer aid, not as a final ISEF poster.

## `paper/references.bib`

The existing record `gurvich2012` points to a publication list rather than the report itself. Keep the verified report title, author, date and institution. Verify the original PDF before the team changes the URL; the third-party HTML transcription has lost some mathematical formatting.

## `README.md`

Add a “Prior research and credit” sentence near the top. Make it clear that the game rule and several numeric examples predate this repository. Link to the existing `paper/references.bib` and `docs/PRIOR_ART_OVERLAP.md`.

## Integrity

The team must write the final ISEF research plan, abstract, and poster themselves. Official rules prohibit using generative AI to draft those items or create citations. They must document the use of AI during the research process.
