#!/usr/bin/env python3
"""
Simple test to verify the Gold claim computations are correct.
This is a minimal test that can be run to check the basic parameters.
"""

def test_parameters():
    """Test parameter computations for j = 9."""
    j = 9

    # Compute A
    A = (2 + 8 * 2**j) // 3
    assert A == 1366, f"A should be 1366, got {A}"
    print(f"[PASS] A = {A}")

    # Compute u
    u = (2 + 2**(j+1)) // 3
    assert u == 342, f"u should be 342, got {u}"
    print(f"[PASS] u = {u}")

    # Verify u mod 3 = 0
    assert u % 3 == 0, f"u mod 3 should be 0, got {u % 3}"
    print(f"[PASS] u mod 3 = 0")

    # Compute h
    h = A // 2
    assert h == 683, f"h should be 683, got {h}"
    print(f"[PASS] h = {h}")

    # Verify h = 2u - 1
    assert h == 2*u - 1, f"h should equal 2u - 1"
    print(f"[PASS] h = 2u - 1")

    # Compute K
    K = (11 * 2**(j+1) - 5) // 9
    assert K == 1251, f"K should be 1251, got {K}"
    print(f"[PASS] K = {K}")

    # Compute derived quantities
    k_star = K + 1
    p = 2 * k_star + A + 2
    N = p + A
    C = 10 * u - 6
    q = (7 * u) // 3

    assert k_star == 1252, f"k* should be 1252, got {k_star}"
    assert p == 3872, f"p should be 3872, got {p}"
    assert N == 5238, f"N should be 5238, got {N}"
    assert C == 3414, f"C should be 3414, got {C}"
    assert q == 798, f"q should be 798, got {q}"

    print(f"[PASS] k* = {k_star}")
    print(f"[PASS] p = {p}")
    print(f"[PASS] N = {N}")
    print(f"[PASS] C = {C}")
    print(f"[PASS] q = {q}")

    # Verify N mod p = A
    assert N % p == A, f"N mod p should equal A, got {N % p} vs {A}"
    print(f"[PASS] N mod p = A")

    # Verify q = 7u/3 is exact
    assert (7 * u) % 3 == 0, f"7u/3 should be exact"
    print(f"[PASS] q = 7u/3 is exact")

    print("\n[PASS] All parameter tests PASSED")


def test_universal_sequence():
    """Test universal sequence computation."""
    # Base values
    base = [0, 1, 1, 1, 1, 0, 1, 0, 1, 1]

    # Compute r(10) using recurrence
    r10 = 1 - base[5]  # r(10) = r(2*5) = 1 - r(5) = 1 - 0 = 1
    assert r10 == 1, f"r(10) should be 1, got {r10}"
    print(f"[PASS] r(10) = {r10}")

    # Compute r(11) using recurrence
    r11 = 1 - max(base[5], base[6])  # r(11) = r(2*5+1) = 1 - max{r(5), r(6)} = 1 - max{0, 1} = 0
    assert r11 == 0, f"r(11) should be 0, got {r11}"
    print(f"[PASS] r(11) = {r11}")

    print("\n[PASS] Universal sequence tests PASSED")


def test_induction():
    """Test induction transformations."""
    j = 9
    A_j = (2 + 8 * 2**j) // 3
    u_j = (2 + 2**(j+1)) // 3
    K_j = (11 * 2**(j+1) - 5) // 9

    # Compute j+6 values
    j6 = j + 6
    A_j6 = (2 + 8 * 2**j6) // 3
    u_j6 = (2 + 2**(j6+1)) // 3
    K_j6 = (11 * 2**(j6+1) - 5) // 9

    # Verify transformations
    assert A_j6 == 64 * A_j - 42, f"A transformation failed"
    print(f"[PASS] A: {A_j} -> {A_j6} = 64*{A_j} - 42")

    assert u_j6 == 64 * u_j - 42, f"u transformation failed"
    print(f"[PASS] u: {u_j} -> {u_j6} = 64*{u_j} - 42")

    assert K_j6 == 64 * K_j + 35, f"K transformation failed"
    print(f"[PASS] K: {K_j} -> {K_j6} = 64*{K_j} + 35")

    print("\n[PASS] Induction transformation tests PASSED")


def main():
    """Run all tests."""
    print("Gold Claim Computation Tests")
    print("=" * 50)

    print("\nTest 1: Parameters (j = 9)")
    print("-" * 50)
    test_parameters()

    print("\nTest 2: Universal Sequence")
    print("-" * 50)
    test_universal_sequence()

    print("\nTest 3: Induction Transformations")
    print("-" * 50)
    test_induction()

    print("\n" + "=" * 50)
    print("[PASS] ALL TESTS PASSED")
    print("=" * 50)


if __name__ == '__main__':
    main()
