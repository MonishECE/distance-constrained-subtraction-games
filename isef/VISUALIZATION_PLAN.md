# Visualization plan using verified numerical data

These are production specifications, not finished poster captions. Students must choose and explain the final figures.

| Visual | Data and generation | Required interpretation |
|---|---|---|
| Legal versus illegal moves | Exact move rule; small hand-checked `(k,m,n,s)` examples | Show the forbidden band `|r-s|<=m`; do not use the erroneous example in `notes/rejected/impact_paper.unsupported.tex.txt` |
| Winning and losing starting heaps | `reference_solver` tests and `fast_interval_solver` | Mark unrestricted starts separately from full states |
| Periodic patterns | Theorem B/C certificates, one complete verified period plus transient where present | Do not imply full-state periodicity from `n=0` when the certificate has `t>0` |
| Universal sequence runs | `src/large_scale_checks.py` recursion output | Display starts 6,8,14,22,30,54,86,118,214 and exact run lengths; label the recurrence as proved |
| Certificate verification | One fresh C++ witness, repeated `k`-row window, and bridge | Explain finite premises plus induction; a long scan alone is not the proof |
| Endpoint-law observations | `notes/current_findings.tex` and Phase 7 arithmetic checks | Use conjecture color/label; distinguish certified interiors, endpoint probes, and failure witnesses |

Use color and shape so P/N and proved/conjectural states remain distinguishable in grayscale. Record script, source data, creator, software, and year for each generated plot. Do not invent an application graphic or claim demonstrated practical impact.
