# Offline verification demo plan

Test this plan before the fair. The exhibit must not depend on internet access.

## Minimal demonstration

1. Use a local clone with no uncommitted changes.
2. Run `python -m unittest tests.test_game_solvers.TheoremCertificateTests.test_theorem_b_representative_certificate -v`.
3. Run `python src/verify_package.py` if time permits.
4. Show one certificate row and explain the repeated window and inclusive bridge.
5. In a **copy**, change one CSV value and run the package verifier. Show its nonzero failure. Never alter preserved evidence in the demo clone.

## Full offline check

Run the independent C++ replay only when the available time and hardware have been tested:

```sh
g++ -std=c++17 -O3 -Wall -Wextra -pedantic -o /tmp/dcsg_replay src/replay_hierarchy_cpp.cpp
/tmp/dcsg_replay --replace --output /tmp/dcsg_demo.jsonl
python src/audit_hierarchy_replay.py /tmp/dcsg_demo.jsonl
```

On Windows, use WSL or a native C++17 compiler with suitable output paths.

## Rehearsal record

- Device and Python/compiler versions: TO TEST
- Minimal command runtime: TO TEST
- Full replay runtime: TO TEST
- Offline test date and student operator: TO TEST
- Corruption negative control result: TO TEST
- Fallback student-created screenshots and individual credits: TO PREPARE

Do not claim a live result that was not observed on the demo device.
