# Figures and mathematical provenance

All figures can be regenerated with `python figures/generate_figures.py` (NumPy + Matplotlib needed). The original repository's certificate data and manuscripts are NOT altered by this script. Figures are for student review and research communication practice, not finished ISEF poster content.

| File | Mathematical inputs | What it does and does not show |
|---|---|---|
| fig_01_legal_moves.png | n=10, k=5, m=1, preceding s=2 | Five candidate removals and exact legality: 4 and 5 legal; 1–3 illegal. |
| fig_02_p_state_grid.png | Exact event solver for k=8,m=1, n=0..60 | Heatmap of true P full-state cells `(n,s)`. This does not classify all parameter values. |
| fig_03_periodicity.png | Exact recurrence k=58,m=1, n=0..2p+50 | Two+ periods of the reported Theorem B pattern; infinite-n status rests on separate repeated-window proof. |
| fig_04_parameter_intervals.png | Theorem C's **reported** 12 finite intervals | Correct x-axis has logarithmic k scale; all 10,323 listed pairs independently recertified in C++ in Phase 5. |
| fig_05_universal_recursion.png | Exact event solver with cap k>n, n<=192 | Nonempty universal rows according to the source proved recurrence; not a finite-k regime theorem. |
| fig_06_evidence_status.png | Canonical theorem source proof status | Separates symbolic proof, computer-assisted fixed cases, and open conjectures. |

Use labels precisely. In particular label `10,323` as independently checked **fixed-parameter** certificates, not a proved infinite-parameter family. Never call the conjectured upper-endpoint formula a theorem.

| fig_07_automatic_block_density.png | Exact closed-form counts for blocks `[5*2^t,6*2^t)` | Alternating limits `1/3` and `2/3`. This is a theorem about the *universal* game, not a finite-k parameter regime. |

Make this figure with `python figures/generate_automatic_figure.py`.
