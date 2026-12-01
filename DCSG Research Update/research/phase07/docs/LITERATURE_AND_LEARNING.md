# Literature review and student learning map

This is a reading and verification checklist, NOT automatically generated final competition citations. All bibliographic details and the relevance to the game's exact rule must be independently checked by the students.

## A. Foundations and reference books

1. Michael H. Albert, Richard J. Nowakowski, David Wolfe, *Lessons in Play: An Introduction to Combinatorial Game Theory*, 2nd edition (2019), especially the subtraction games section 7.6. Publisher: https://www.routledge.com/Lessons-in-Play-An-Introduction-to-Combinatorial-Game-Theory-Second-Edition/Albert-Nowakowski-Wolfe/p/book/9781032475660
   - Learn impartial positions, legal options, P/N status, induction, and subtraction-game examples.
2. E. R. Berlekamp, J. H. Conway, R. K. Guy, *Winning Ways for Your Mathematical Plays*, Volume 1, 2nd edition, A K Peters (2001). Publisher listing: https://www.routledge.com/Winning-Ways-for-Your-Mathematical-Plays-Volume-1/Berlekamp/p/book/9781138427587
   - Learn the classical Sprague–Grundy background and limits of transferring traditional subtraction-game methods to previous-move games.

## B. Research papers to inspect

3. *On the linearity of the periods of subtraction games* (Theoretical Computer Science, 2024; DOI 10.1016/j.tcs.2023.114350). https://doi.org/10.1016/j.tcs.2023.114350
   - Compare claims about parameter-dependent periods in ordinary fixed-subtraction-set games; distinct rules must be stated.
4. *Aperiodic Subtraction Games* (Electronic Journal of Combinatorics, 2011). https://www.combinatorics.org/ojs/index.php/eljc/article/view/v18i2p19
   - Understand what periodicity results depend on, and avoid asserting that all variations are trivially periodic.
5. *Cumulative Subtraction Games* (Electronic Journal of Combinatorics, 2019). https://www.combinatorics.org/ojs/index.php/eljc/article/view/v26i4p52
   - Compare memory/state-dependent generalizations carefully; scoring setup differs from this normal-play game.
6. *Superpolynomial period lengths of the winning positions in the subtraction game* (International Journal of Game Theory; DOI 10.1007/s00182-024-00911-5). https://doi.org/10.1007/s00182-024-00911-5
   - Period growth can be mathematically subtle even in ordinary games.
7. *Purely Periodic Three-move Subtraction Games* (2026 preprint). https://arxiv.org/abs/2609.05358
   - Example of rigorously distinguishing sufficient periodicity criteria from observed patterns in a different ruleset.

## C. Explicit comparison grid for each paper

For each article record: permitted move set; whether prior move is remembered; heap vs multi-heap; normal vs misère/scoring; exact theorem; proof method; known parameter dependence; differences from D(k,m); possible novelty collision. Do not write 'first ever' or 'novel' unless the comparison is documented.

## D. Eight-session learning progression

1. Normal-play games, P/N induction: manually solve n=0..12 for k=3,m=1.
2. Why (n,s) is the state: construct two equal heaps with different outcomes after different s.
3. Exact recurrence: prove interval theorem independently and compare direct vs interval solvers.
4. Finite-state systems: prove eventual periodicity by bounded windows.
5. Modular arithmetic: prove least period of a 3-residue indicator or classify collapse cases.
6. Computer-assisted proofs: explain why k equal rows plus bridge certify all n.
7. Universal recurrence: derive parity-dependent midpoint candidates and test base rows.
8. Parameter-regime theory: distinguish the proven lower-boundary obstruction from the open upper boundary and propose falsifiable inequalities.

## E. ISEF use restrictions

Review the official current 2026–27 ISEF rules and AI policy at https://www.societyforscience.org/isef/international-rules/ and https://www.societyforscience.org/isef/international-rules/rules-for-all-projects/ . Those rules state students may not use generative AI to write the research plan, abstract, poster, or create citations. Accordingly, this file is research assistance and a reading guide, not submitted competition text. Students should conduct their own research, write their own required submission materials, verify every citation, and disclose assistance as required.
