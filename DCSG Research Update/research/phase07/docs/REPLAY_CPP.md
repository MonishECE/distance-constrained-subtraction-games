# Independent C++ certificate replay

**Status:** The C++ run passed all 10,323 fixed parameter pairs.
This is not a proof of a formula for infinitely many parameter values.

## What it does

The program calculates each full game row from the exact recurrence.
It uses integer arithmetic. It does not read the original certificate CSV.
For a parameter pair `(k,A)`, it sets `p=2*k+A+2`.
It then finds `k` consecutive equal rows at distance `p`.
It compares the complete starting-position bridge with the three-residue rule.

These finite checks satisfy the published induction lemmas.
Thus they prove the claimed starting rule for that fixed pair and every
nonnegative heap size, if the recurrence and implementation are correct.

A 64-bit rolling hash finds possible repeated windows quickly.
The program **always compares every row in a candidate window exactly**.
It never accepts a hash match without an exact comparison.

## Build and run from the overlay root

```sh
g++ -std=c++17 -O3 -Wall -Wextra -pedantic -o replay_cpp src/replay_hierarchy_cpp.cpp
./replay_cpp --output artifacts/replay_local_cpp.jsonl
python tests/audit_cpp_replay.py --file artifacts/replay_local_cpp.jsonl
```

If you run again with the same output name, the program refuses to append
another copy of the same records. To start a fresh independent run, use a new
output filename. You can also use the explicit `--replace` option on a
GENERATED checkpoint file after you back it up.

To split work into two batches:

```sh
./replay_cpp --output artifacts/replay_local_cpp.jsonl --max-cases 2583
./replay_cpp --output artifacts/replay_local_cpp.jsonl --from-index 2583 --max-cases 7740
```

The second command checks that the first checkpoint has 2,583 lines.

## Results measured in this revision

- 2,583 earlier pairs: 0.79 seconds in one C++ run.
- 7,740 j=13 pairs: 11.98 seconds in one C++ run.
- 10,323 unique records: all checks passed.
- 3,067 C++ witnesses were compared with a separate Python solver.
  The exact window starts, periods, and bridges agree.

The times measure the current container. They are not guaranteed run times
on other machines.

## Limits

The program independently implements the same mathematical recurrence.
It is not a symbolic proof that the conjectured endpoint law holds for all
odd group indices. It does not resolve originality of the larger theorem.

The program also does not compile the original manuscript. That check must
be done in the full original repository.
