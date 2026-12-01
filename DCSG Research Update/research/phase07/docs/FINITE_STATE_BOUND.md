# An elementary sharpening of the finite-state bound

**Status:** Self-contained consequence of the existing interval theorem, not asserted to be an original or competition-level result. Students should re-prove it and check prior literature before incorporating it into the manuscript.

For a fixed `k>=1, m>=0`, every losing full-state row `Q_n` is empty, full, or an interval of size at most `2m+1` by Theorem A.

Define `h = min(k, 2m+1)` and

`B(k,m) = 1 + sum_{ell=1}^h (k-ell+1) + (1 if k>2m+1 else 0)`.

Then the number of allowable row configurations is at most `B(k,m)`. The first term counts the empty row, the sum counts nonempty intervals of length at most `h`, and the final term counts the full row when it is not already among those intervals. These possibilities may overcount rows realizable in the actual recurrence, but never undercount them.

Each block of `k` consecutive rows belongs to a state space with at most `B(k,m)^k` configurations. The finite-memory recurrence advances these blocks deterministically, so by the pigeonhole principle the eventual row period is at most `B(k,m)^k` and the first repeated block occurs within at most `B(k,m)^k+1` sampled blocks. The index of the beginning of the eventual period is less than `B(k,m)^k` when indexing the sequence of windows from zero. This improves the coarse bound `2^(k^2)` whenever `B(k,m)<2^k`.

For `m=1` and `k>=4`, `B(k,1)=3k-1`, so the period bound improves from `2^(k^2)` to `(3k-1)^k`. This remains much larger than the observed affine periods and cannot itself prove Theorem B or C. The bound is also not guaranteed to be smaller than `2^(k^2)` for small k; when presenting a numeric upper bound, one can use `min(2^k, B(k,m))^k` instead.

## Proof-check exercise

1. Verify `B(4,1)=11` using intervals of lengths 1,2,3, plus the empty and full rows.
2. Explain why non-full intervals have length at most `2m+1`.
3. Explain why a repeated k-row block yields permanent periodicity.
4. Show why merely counting legal configurations does not prove the *least* period.
