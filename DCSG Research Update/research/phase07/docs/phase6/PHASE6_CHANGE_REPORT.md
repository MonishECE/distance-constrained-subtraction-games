# Phase 6 changes and checks

This overlay keeps every valid source theorem, dataset, and earlier verification result. It does not replace original GitHub files.

1. Completed an independent line-by-line run-hierarchy proof review. Added an exact symbolic identity tester. Direct recurrence checks reach two million values.
2. Investigated Gurvich's parameter convention. Compared the opening move rule with printed experimental patterns. Ran exact `k=56..59` prefix tests.
3. Regenerated all 10,323 full fixed-parameter certificates with the existing independent C++ implementation. The fresh output matches the previous run byte for byte.
4. Found a stronger finite-parameter result: 10,251 full-row sequences repeat immediately with the candidate period. Only 72 records use later starting windows. Verified the seven-parameter boundary layer in all ten large intervals.
5. Added a careful technical appendix and a standalone LaTeX supplement for the immediate-row result. Both the run-proof review and new supplement compile without reported LaTeX warnings.
6. Added ISEF 2027 rule notes and a concrete plan for the still-open uniform theorem.
7. Updated the safe source-edit proposal to explain the prior-art parameter convention clearly; it still refuses to edit the GitHub main branch.

No theorem in the original repository has been deleted or changed. No full clone was available to run the original combined test suite or its integrated LaTeX build.
