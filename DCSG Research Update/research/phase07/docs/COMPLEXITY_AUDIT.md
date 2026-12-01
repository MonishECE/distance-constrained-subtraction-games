# Specific source-code issue: fast solver runtime claim

**Location:** `src/fast_solver.py` module docstring on `main`.

It states, in effect, that non-full rows schedule O(2m+1) events, full rows schedule O(k) events, *full rows occur with density O(1/k)*, and therefore the entire solve is O(N). The density statement has no parameter qualification and is false for some legal parameter values.

**Counterexample.** Fix any `k>=2` and `m>=k-1`. Then `|r-s|<=k-1<=m` for every pair `r,s in {1,...,k}`. After any previous removal, no next removal is legal; hence every P-row `Q_n` is full. The implementation therefore schedules up to k events in essentially every row and uses Θ(Nk) event updates whenever the output horizon N is much larger than k. (First starts n>=1 are winning because the first player may remove 1.)

**Safe replacement for the performance claim:** `There are O(N) base steps and O(sum_{n<=N} |Q_n|) event registrations. From the interval theorem, this is O(N*min(k,2m+1)+F*k) where F is the number of full rows, and O(Nk) in the worst case. The solver can be near linear in regimes with few full rows and fixed m, but this property is not universal.`

The counterexample does not invalidate the solver's outputs or the mathematical certificate induction; it corrects a computational complexity statement. A minimal patch is in `patches/fast_solver_complexity.patch`.
