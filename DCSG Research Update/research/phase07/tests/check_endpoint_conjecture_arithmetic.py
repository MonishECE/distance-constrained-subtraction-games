#!/usr/bin/env python3
"""Check arithmetic of an OPEN conjecture. NOT a game/certificate verifier."""

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')


# j<=13: original fixed-parameter certificates.
# j>=15: endpoint probes reported in notes/current_findings.tex.
# None of these entries proves a parameter-uniform endpoint law.
DOCUMENTED = {
    7: 313, 9: 1251, 11: 5007, 13: 20025,
    15: 80099, 17: 320399, 19: 1281593,
    21: 5126371, 23: 20505487,
}


def candidate_kmax(j: int) -> int:
    """Conjectured upper endpoint. Requires odd j >= 7."""
    if j < 7 or j % 2 == 0:
        raise ValueError("Only odd j >= 7")
    correction = {1: 1, 3: -5, 5: 7}[j % 6]
    return (11 * (2 ** (j + 1)) + correction) // 9


def main() -> None:
    for j, recorded in DOCUMENTED.items():
        candidate = candidate_kmax(j)
        assert candidate == recorded, (j, candidate, recorded)
        a = (2 + 8 * 2 ** j) // 3
        deficit = a - candidate
        correction = {1: 5, 3: 11, 5: -1}[j % 6]
        assert 9 * deficit == 2 ** (j + 1) + correction, j
    print(f"PASS: arithmetic matches {len(DOCUMENTED)} documented endpoint values")
    print("NOT CHECKED: game recurrence for candidate endpoints")
    print("NOT PROVED: parameter-uniform law or all interior parameters")
    for j in (25, 27):
        print(f"OPEN prediction j={j}: K_j={candidate_kmax(j)}")


if __name__ == '__main__':
    main()
