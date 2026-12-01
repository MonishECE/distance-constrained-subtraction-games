# Phase 8 change report

**Project:** Distance-Constrained Subtraction Games  
**Scope:** Upper-endpoint theorem, independent verification, ASD-STE100-style technical explanation

## Mathematical changes

- Proved an exact formula for the full losing-state row at the first restricted heap `n=k+1` for every `k>=9` when `m=1`.
- Derived a fast necessary condition for the three-residue starting template. The condition uses one or two universal-sequence values. It is not sufficient.
- Recovered the known lower-boundary obstruction from that theorem and the universal run hierarchy.
- Rewrote the proposed upper endpoint in terms of the preceding run start `u` and its residue modulo 3.
- Derived exact child-index identities `C+2`, `C+3`, `C+4`, and `C+5`. The identities are arithmetic, not a uniform game proof.
- Proved a local upper-failure condition in terms of `B_(p+h)`. The row conditions needed to apply it for every group remain open.

## Computational changes

- Added an independent event-driven C++ solver that uses a ring buffer of `k+1` event slots.
- Verified 20 boundary-side computations for odd groups `j=7..25`.
- Compared the streaming solver against a separate full-array solver for eight groups.
- Certified both candidate `j=25` endpoint parameters using full exact `k`-row windows and complete starting-position bridges.
- Computed the first upper-adjacent failure at `j=25`, `k=82,021,946`, `n=343,000,866`.
- Verified the lower-adjacent failure using a proved universal-sequence result.
- Tested the first-restricted-heap theorem for `k=9..3000` and cross-checked small cases by direct Boolean recursion.

## What is not complete

- No parameter-uniform theorem for the proposed upper endpoints.
- No certificate for every interior `k` of the new `j=25` candidate interval.
- No proof that future groups obey the observed local row formulas.
- No complete literature originality assessment.
- No edits or pushes to the original GitHub repository.

## Integration rule

Copy these files into a new research branch or a separate research folder. Do not replace the original theorem files until the student authors have checked each proof and test. The two `j=25` endpoint certificates are additional evidence. They do not replace the original `10,323` fixed-parameter certificate records.
