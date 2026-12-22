# AI-use inventory and student completion record

**Status:** Working disclosure record, updated 11 December 2026 and 22 December 2026. This is not an ISEF form. Each student and the Adult Sponsor must check it against the official rules and the affiliated fair's instructions.

## Update: 22 December 2026 — simplified student package

On 22 December 2026, **Freebuff (AI coding assistant "Buffy")** worked in the cloned repository on a new branch, `education/theorem-a-first`, created from `main` commit `326819c`.

The assistant:

- cloned and inspected the original repository and its evidence;
- selected and verified the simplified scope: Theorem A as centerpiece, Theorem B as a supporting 21-value application, Theorem C as the universal even-odd recurrence;
- wrote the student-oriented documents under `simplified/` (theorem guides, foundations, worked examples, study guide, practice questions, proof dependencies, originality review, limitations, verification report, changelog, exclusion record, and supplementary summaries);
- wrote and ran an independent set-based verifier (`simplified/verify_examples.py`), a reproducible benchmark (`simplified/benchmark_interval.py`), and an SVG figure generator (`simplified/make_figures.py`);
- ran the original repository verification commands and the existing unit test suite;
- updated the branch root `README.md` to link the simplified package while keeping the original research links, and added this disclosure.

It did **not** write an official fair abstract, poster, research plan, or submission citation list, and it did not invent student contributions or research logs.
The assistant did not push the branch or touch `main`.

An independent audit was run after the initial commit (`6600f14`). The assistant then corrected the defects the audit found in the simplified documents and verifier descriptions, and regenerated the proof-dependency figure.
See `simplified/CHANGELOG.md`, section "Post-audit corrections".

All work on this branch is AI-assisted and must be reviewed, independently reconstructed, and owned by the students before any presentation.

## Confirmed earlier assistance (10–11 December 2026)

The 10–11 December 2026 maintenance session used **OpenCode with Kimi K3.1 Pro (NVIDIA provider)**. The assistant inspected the repository; repaired verification code; added tests and CI; ran independent computations; searched sources; and prepared technical audit and compliance-support documents. It did not write an ISEF abstract, research plan, poster narrative, or submission citation for the students.

The students must review every change. Commit authorship identifies the person committing, not the extent of AI assistance.

## Evidence about earlier assistance

- `audits/2026-10-12/distance-subtraction-audit-2026-10-12.md` refers to a **Muse-Spark session**, but says that the session was not supplied. The repository evidence does not establish which artifacts that tool created.
- `DCSG Research Update/HOW_TO_PUBLISH.md` refers to a **ChatGPT GitHub integration** that received HTTP 403. This records an attempted integration, not authorship of every supplement file.
- The origin of other earlier code, proof notes, figures, and documents is **not established by repository evidence alone**. Do not write “AI did not write this” without a reliable record.

## Artifact inventory for students to complete

| Artifact or path | Student owner(s) | AI tool and date | Exact AI role | Student verification and changes | Evidence/link |
|---|---|---|---|---|---|
| `src/`, `methodology/` before this maintenance branch | TO COMPLETE | TO COMPLETE | TO COMPLETE | TO COMPLETE | TO COMPLETE |
| `paper/`, `overleaf/` before this maintenance branch | TO COMPLETE | TO COMPLETE | TO COMPLETE | TO COMPLETE | TO COMPLETE |
| `DCSG Research Update/research/phase07` through `phase11` | TO COMPLETE | TO COMPLETE | TO COMPLETE | TO COMPLETE | TO COMPLETE |
| Existing figures and generated tables | TO COMPLETE | TO COMPLETE | TO COMPLETE | TO COMPLETE | TO COMPLETE |
| `maintenance/isef-2027-research-audit` code and tests | TO COMPLETE | OpenCode, Kimi K3.1 Pro, 2026-12-10–11 | Programming, review, test design, execution | TO COMPLETE | Branch and session log |
| `audit/`, `literature/`, `isef/` support documents on this branch | TO COMPLETE | OpenCode, Kimi K3.1 Pro, 2026-12-10–11 | Technical audit and preparation aids | TO COMPLETE | Branch and session log |
| `simplified/` student package on `education/theorem-a-first` | TO COMPLETE | Freebuff (Buffy), 2026-12-22 | Scope selection, drafting, code, figures, benchmark, independent verification, audit preparation | TO COMPLETE | Branch commit and this record |
| Root `README.md` simplified-package section and this `AI_USE.md` update | TO COMPLETE | Freebuff (Buffy), 2026-12-22 | Documentation links and AI-use disclosure | TO COMPLETE | Branch diff |

Add one row for each later use. Preserve prompts, output, dates, and the student's independent checks when the affiliated fair requests them.

## 2027 rule boundary

The official Rules for All Projects allow AI as a cited project resource. They require independent student work and the researcher's own words in presented materials. They prohibit generative AI from writing the **research plan, abstract, poster, or citations**.

Consequently:

- Source inventories and verification reports here are research aids, not submission citations. Students must locate, read, and verify the original sources, then write their own citations.
- Blank poster areas and checklists are not poster narrative. Students must supply all displayed words themselves.
- AI-assisted proof explorations require independent student derivation and fair-official review when their use is unclear.
- AI-created or AI-modified graphics need individual disclosure under the Display & Safety rules.

Official sources, checked 10 December 2026:

- https://www.societyforscience.org/isef/international-rules/rules-for-all-projects/
- https://www.societyforscience.org/isef/international-rules/display-safety-rules/
- https://www.societyforscience.org/isef/international-rules/faq

## Required student attestations — not yet answered

- [ ] We identified every material AI contribution to the best of our knowledge.
- [ ] We can explain and reproduce the work assigned to each of us without AI output.
- [ ] We independently checked the mathematical arguments and code that we present as ours.
- [ ] We wrote the research plan, abstract, poster, and citations ourselves.
- [ ] We disclosed AI-generated or AI-modified graphics individually.
- [ ] We asked our Adult Sponsor or fair SRC about every uncertain use.

Names, signatures, and dates: **TO COMPLETE BY THE THREE STUDENTS AND ADULT SPONSOR.**
