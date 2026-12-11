# Manuscript consistency and required student revisions

This report supplies mathematical facts and evidence locations. It does not replace the student research paper or write an ISEF submission.

## High-priority content revisions

| Location | Issue | Facts the students must address | Disposition |
|---|---|---|---|
| `paper/main.tex:14`, `notes/current_findings.tex:72` | Gurvich is called only an adjacent thread. | Gurvich 2012 defines the same distance rule with convention `P_(k+1) ↔ D(k,m)`. It prints the A=14,k=11; A=22,k=17; and A=86,k=58,59 formulas as unproved observations. | NEEDS STUDENT REVIEW. Explain direct overlap and distinguish prior observation from new proof. |
| `paper/shared/works_cited.tex`, `paper/references.bib` | Closest literature is missing; Gurvich links to an indirect publication list. | Add student-verified primary sources for Gurvich, Whinihan, Schwenk, Golomb, and relevant automatic-sequence work. Use the RUTCOR report index or archived primary report. | NEEDS STUDENT REVIEW. AI must not create submission citations. Source leads are in `literature/ORIGINALITY_REVIEW.md`. |
| `paper/theorems/theorem_B.tex`, `paper/theorems/theorem_C.tex` | Text can be read as presenting the displayed formulas as new observations. | k=58,59 and the two small-group formulas appeared in Gurvich. The rigorous finite-window proofs are the contribution candidates. Other values were not located in the checked sources. | NEEDS STUDENT REVIEW. Change framing, not the proved formulas. |
| `paper/theorems/theorem_C.tex:141,154` | Small-group coverage is incomplete after the new certificate. | A=14,k=13 has full-state period 210=5×42, bridge through 222, and least starting period 14. k=12 fails at n=53; k=14 fails at n=14 by the immediate upper bound. This is another disconnected maximal interval. | NEEDS STUDENT REVIEW. Do not change the 10,323 count; identify this as an additional fixed-k certificate if included. |
| `paper/theorems/theorem_C.tex:195-199` | “No closed form is known” omits the project's explicit candidate law. | A three-residue formula and two-step recurrence reproduce documented endpoints through j=23. They remain conjectures; the parameter-uniform transition-row induction is missing. | NEEDS STUDENT REVIEW. Cite the conjecture accurately and retain exceptions j=3,5. |
| `paper/main.tex`, theorem supplements | Phase 10/11 first-, second-, and third-loss results are absent. | Independent review found the proofs substantially sound, conditional on Theorem C and earlier phases. The fourth loss is not implied by the first three. | NEEDS STUDENT REVIEW. Decide scope and derive the results independently before integration. |
| `notes/UPGRADE_PATH.historical.md` | “New game/new class” and award-level predictions are unsupported. | Gurvich disproves the first claim. ISEF publishes criteria, not predictions of Grand Award or STS outcomes. | FIXED BY WARNING AND RELOCATION. Original text preserved; do not use as submission guidance. |
| Former root `impact_paper.tex` | Unsupported adoption, application, and novelty claims; mathematical errors; invalid LaTeX. | GitHub metrics and external use are not evidenced. The k=5,m=2,s=3 example gives no legal r in {1,...,5}. j=13 added 7,740 pairs, not over 10,000. | FIXED BY QUARANTINE. Preserved unchanged at `notes/rejected/impact_paper.unsupported.tex.txt`; excluded from release. |

## Proof-specific clarification

- Phase 10's final `n=2a` step now explicitly excludes old children of sizes 1–4. This closes an expository gap, not a counterexample. Both Markdown and LaTeX supplement sources were updated, and the PDF rebuilt.
- Theorem A's interval proof correctly includes empty and full rows. Its finite-memory bound is `2^(k^2)` windows, not a least-period bound.
- Theorem B's inclusive bridge and three-element least-period argument are consistent with the verifier.
- Theorem C's recurrence uses `m>=5` in its induction step; the base rows through 9 are necessary and present.
- The 10,323 interval certificates do not include the eight separate collapse cases. Reports must distinguish these sets.

## Verification and build consistency

- `src/sync_manuscripts.py` now covers main and Theorems A/B/C. All four standalone Overleaf files were regenerated. The previous A/B drift is fixed.
- Tectonic 0.15.0 compiled all 19 active standalone documents. Twelve fragments were correctly not compiled as standalone papers.
- The integrated and Overleaf manuscripts have overfull-box and annotation-out-of-page warnings. Students should inspect layout before publication; these are nonfatal build warnings.
- The rejected impact paper fails at line 59 because the `Theorem` environment is undefined. It also has further invalid commands and a missing standalone bibliography; no repair was attempted because its content is unsuitable.
- `paper/references.bib` is not the bibliography used by `paper/main.tex`; the integrated source expands `shared/works_cited.tex`. Keep both bibliography paths consistent if students edit them.

## Additional certified results not yet integrated

- `notes/A14_FOURTH_LOSS.md`: fourth-loss outcomes for A=14,k=10..13 and the k=13 template certificate. At k=10 and k=12, central-row certificates plus the spacing reduction support the fourth loss. Four row identities remain the next symbolic target.
- `notes/M2_EXTENSION.md`: eight fixed-k m=2 certificates and six computational-only cases under the documented bounded search. No general m=2 theorem is justified.

The students must decide whether these results belong in the paper and must write any revised discussion themselves.
