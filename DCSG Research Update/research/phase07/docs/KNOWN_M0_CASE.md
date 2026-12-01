# Known exact infinite family for m=0 (a learning exercise)

**Prior source:** Gurvich (2012). This is not a new theorem from the team.

Fix an even integer `k>=2`. In `D(k,0)`, a player can remove any number from `1` through `k`, but cannot repeat the preceding removal.

**Claim:** The unrestricted starting position is losing exactly when `n` is a multiple of `k+1`.

**Proof:** First take `n=q(k+1)`. The second player replies to each removal `r` with `k+1-r`. The response is in the allowed range. The response is not `r` because `k+1` is odd. Each pair of removals takes `k+1` counters. The second player makes the last move. Thus a start with a multiple of `k+1` is losing.

If `n` is not divisible by `k+1`, the first player removes `r=n mod (k+1)` counters. This is legal because `1<=r<=k`. It leaves a multiple of `k+1` to the opponent. The second-player strategy from the preceding paragraph works even if the position has a preceding move: the player using it only needs to reply to the opponent's actual legal removal. Thus the first player can force a win.

The least period of the unrestricted loss indicator is `k+1`.

**Why this example matters:** It shows how a simple strategy can give a proof for every even `k`. It is a good model for understanding what a genuinely uniform theorem requires. It does not solve the more difficult `m=1` parameter regimes.

**Check:** `tests/prior_art_overlap_audit.py` verifies a larger collection of cases and checks independent examples from the 2012 report.
