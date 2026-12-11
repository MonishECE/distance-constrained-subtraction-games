# Upper-endpoint law: evidence and unresolved proof step

**Status:** Conjecture. No uniform game theorem is proved here.

For odd `j>=7`, define

`A_j=(2+8*2^j)/3` and `d_j=A_j-K_j`.

The proposed deficit formula is

`d_j=(2^(j+1)+delta_j)/9`,

where `delta_j=5,11,-1` for `j=1,3,5 (mod 6)`, respectively. Equivalently,

`K_j=(11*2^(j+1)+epsilon_j)/9`,

with `epsilon_j=1,-5,7` in the same residue classes.

This implies the two-step recurrence `d_(j+2)=4d_j+c_j`, with corrections `c_j=-1,-5,+1`. The identity `2^6=1 (mod 9)` explains why the arithmetic residues can repeat. It does not explain why the game selects these endpoints.

## Checks performed

- `check_endpoint_conjecture_arithmetic.py`: formula matches all nine documented endpoint values from j=7 through j=23.
- `verify_endpoint_candidate_algebra.py`: integrality and two-step identities checked for 98 odd indices.
- `upper_boundary_obstruction_audit.py`: twelve exact side-by-side row transitions passed at the endpoint and adjacent parameter for j=7,9,11,13,15,17.
- The j=15 and j=17 outputs reproduce the same failure heap `n=p+A_j` used by the earlier upper-boundary mechanism.
- A fresh WSL run of `phase08/phase8_verify.py` passed exact fixed-k row certificates for both j=25 endpoints and the lower-adjacent counterexample.

These checks do not certify every interior parameter after j=13. They do not prove the law for all j. The value `K_25=82021945` now has fixed-k endpoint certificates in the supplement, but its interval interior remains open. `K_27=328087779` remains an arithmetic prediction without that fresh endpoint check in this audit.

## Failed naive generalization

Validity at `(k,A)` cannot simply be mapped to `(4k+2,4A-2)`. At j=11, the naive image of the upper endpoint is 20030, but k=20026 already fails at n=83746. Preserve this counterexample in any proof attempt.

## Exact missing lemma

For each odd `j>=7`, derive a symbolic piecewise-affine description of the finite rows `Q_n(k,1)` uniformly for

`k_min(j) <= k <= K_j`,

and prove each branch stable under the exact recurrence. In particular, the proof must show both:

1. a repeated k-row window and complete starting bridge for every k in the interval;
2. the first failure at `k=K_j+1`, including the correction determined by `j mod 6`.

Endpoint certificates alone do not prove the interior. Membership tests at the upper boundary are not monotone in k, so binary search and monotonicity arguments are invalid. The unresolved step is the **parameter-uniform transition-row induction**, not another arithmetic rearrangement of the conjecture.
