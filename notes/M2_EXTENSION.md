# m=2 extension: bounded computational and certificate results

**Evidence:** `data/certificates/m2_small_checks.json`.  
**Method:** Reproduce every stored m=2 scan through n=10,000. Compare event, interval, and direct Boolean solvers at each certificate bridge. Search for a repeated full-state window with displacement up to four times the candidate starting period.

All 14 records for `k=2,...,15` reproduced their stored preperiod, period, and residues. Eight cases have fixed-k certificates plus induction. Six cases have computational support only under this bounded search.

| k | Starting period and residues | Full-state certificate |
|---:|---|---|
| 2, 3 | period 1; no losing residue after the preperiod | period 1 |
| 4–9 | period 1; no losing residue after the preperiod | no witness found through 4 times the starting period |
| 10 | period 11; residue `{0}` | period 11, t=3 |
| 11 | period 61; residues `{0,13,25,37,49}` | period 61, t=0 |
| 12 | period 13; residue `{0}` | full-state period 52, t=0 |
| 13 | period 14; residue `{0}` | full-state period 56, t=25 |
| 14 | period 15; residue `{0}` | full-state period 30, t=27 |
| 15 | period 16; residue `{0}` | full-state period 32, t=53 |

A full-state period can exceed the least starting-position period. A search with displacement equal only to the starting period can therefore miss a valid certificate.

## Possible lemmas, not general claims

- At k=10 and k=12,...,15, the certified losing starts are exactly the nonnegative multiples of k+1.
- The k=11 pattern is different: period 61 with five nonzero-spaced residue classes including zero.
- Several early k values have no positive losing starts after a short preperiod, but the bounded full-state search does not justify an all-n claim for k=4,...,9.

The next useful step is to explain the transition at k=11 and derive the full-state period multipliers symbolically. Do not generalize the multiples-of-k+1 pattern to arbitrary k or m.

Reproduce with:

```sh
python src/m2_small_checks.py --out data/certificates/m2_small_checks.json
```
