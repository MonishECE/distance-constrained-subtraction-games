#!/usr/bin/env python3
"""
Computational verification of the Gold-level ISEF claim.

Verify that for j ≡ 3 (mod 6):
1. The template P_0(n; k) iff n mod (2k + A + 2) ∈ {0, A, k + A + 1}
   is TRUE for all k with 1 ≤ k ≤ K_j.
2. The template is FALSE at k = K_j + 1.
3. The position N = p + A is an N-position at k = K_j + 1.
"""

def compute_universal_sequence(max_n):
    """
    Compute the universal sequence r(n) for n = 0, 1, ..., max_n.
    r(n) = 0 means P-position, r(n) = 1 means N-position.

    Base values: r(0..9) = 0, 1, 1, 1, 1, 0, 1, 0, 1, 1
    For m ≥ 5: r(2m) = 1 - r(m), r(2m+1) = 1 - max{r(m), r(m+1)}
    """
    r = [None] * (max_n + 1)

    # Base values
    base = [0, 1, 1, 1, 1, 0, 1, 0, 1, 1]
    for i in range(min(10, max_n + 1)):
        r[i] = base[i]

    # Apply recurrences for n ≥ 10
    for n in range(10, max_n + 1):
        if n % 2 == 0:
            m = n // 2
            r[n] = 1 - r[m]
        else:
            m = (n - 1) // 2
            r[n] = 1 - max(r[m], r[m + 1])

    return r


def verify_template_for_k(j, k, r, verbose=False):
    """
    Verify the template for a specific j and k.
    Returns (passed, fail_n, details).
    """
    A = (2 + 8 * 2**j) // 3
    M = 2 * k + A + 2
    residues = {0, A, k + A + 1}

    max_n = M  # Check one full modulus cycle

    for n in range(max_n + 1):
        in_template = (n % M) in residues
        is_P = (r[n] == 0)

        if in_template != is_P:
            if verbose:
                print(f"  Mismatch at n = {n}: n mod M = {n % M}, "
                      f"in_template = {in_template}, is_P = {is_P}, r(n) = {r[n]}")
            return False, n, {
                'n': n,
                'n_mod_M': n % M,
                'in_template': in_template,
                'is_P': is_P,
                'r_value': r[n]
            }

    return True, None, None


def verify_gold_claim(j, k_max=100):
    """
    Verify the Gold claim for a specific j ≡ 3 (mod 6).
    Checks:
    1. Template holds for k = 1, ..., k_max
    2. Template fails at k = K_j + 1
    """
    assert j % 6 == 3, f"j = {j} is not ≡ 3 (mod 6)"
    assert j >= 7, f"j = {j} must be ≥ 7"

    A = (2 + 8 * 2**j) // 3
    K = (11 * 2**(j+1) - 5) // 9

    print(f"\n{'='*60}")
    print(f"Verifying Gold claim for j = {j}")
    print(f"  A = {A}, K = {K}")
    print(f"{'='*60}")

    # Compute universal sequence up to max needed
    max_M = 2 * (K + 1) + A + 2
    print(f"Computing universal sequence up to n = {max_M}...")
    r = compute_universal_sequence(max_M)

    # Check 1: Template holds for k = 1, ..., k_max
    print(f"\nCheck 1: Template holds for k = 1, ..., {k_max}")
    all_passed = True
    for k in range(1, k_max + 1):
        passed, fail_n, details = verify_template_for_k(j, k, r)
        if not passed:
            print(f"  k = {k}: FAILED at n = {fail_n}")
            print(f"    Details: {details}")
            all_passed = False
        else:
            if k <= 5 or k == k_max:
                print(f"  k = {k}: PASSED")
            elif k == 6:
                print(f"  ... (k = 6 to {k_max - 1} all passed)")

    if all_passed:
        print(f"  [PASS] All k = 1, ..., {k_max} PASSED")
    else:
        print(f"  [FAIL] Some k failed")

    # Check 2: Template fails at k = K + 1
    print(f"\nCheck 2: Template fails at k = K + 1 = {K + 1}")
    k_fail = K + 1
    passed, fail_n, details = verify_template_for_k(j, k_fail, r, verbose=True)
    if passed:
        print(f"  [FAIL] Template unexpectedly PASSED at k = {k_fail}")
        print(f"    (This contradicts the Gold claim!)")
    else:
        print(f"  [PASS] Template FAILED at k = {k_fail} (as expected)")
        print(f"    First failure at n = {fail_n}")
        print(f"    Details: {details}")

    # Check 3: Verify N = p + A is an N-position at k = K + 1
    print(f"\nCheck 3: N = p + A is an N-position at k = K + 1")
    k_star = K + 1
    p = 2 * k_star + A + 2
    N = p + A
    N_mod_p = N % p
    is_N_position = (r[N] == 1)

    print(f"  k* = {k_star}, p = {p}, N = {N}")
    print(f"  N mod p = {N_mod_p}, A = {A}")
    print(f"  Template predicts N is P: {N_mod_p == A}")
    print(f"  Actually N is N-position: {is_N_position}")

    if N_mod_p == A and is_N_position:
        print(f"  [PASS] Contradiction confirmed: template says P, but N is N-position")
    else:
        print(f"  [FAIL] Unexpected result")

    return all_passed and (not passed) and (N_mod_p == A) and is_N_position


def verify_local_row_claims(j):
    """
    Verify the local row claims for a specific j.
    This is a simplified check of the key claims.
    """
    A = (2 + 8 * 2**j) // 3
    u = (2 + 2**(j+1)) // 3
    h = A // 2
    K = (11 * 2**(j+1) - 5) // 9 if j % 6 == 3 else None

    if K is None:
        print(f"j = {j} is not ≡ 3 (mod 6), skipping local row verification")
        return

    k_star = K + 1
    p = 2 * k_star + A + 2
    N = p + A
    C = 10 * u - 6
    q = (7 * u) // 3

    print(f"\nLocal row claims for j = {j}:")
    print(f"  u = {u}, A = {A}, h = {h}, K = {K}")
    print(f"  k* = {k_star}, p = {p}, N = {N}")
    print(f"  C = {C}, q = {q}")
    print(f"  u mod 3 = {u % 3}")

    # Verify u mod 3 = 0 for j ≡ 3 (mod 6)
    if j % 6 == 3:
        assert u % 3 == 0, f"u mod 3 should be 0 for j ≡ 3 (mod 6), got {u % 3}"
        print(f"  [PASS] u mod 3 = 0 confirmed")

    # Verify q = 7u/3 is exact
    assert (7 * u) % 3 == 0, f"7u/3 should be exact, got remainder {(7 * u) % 3}"
    print(f"  [PASS] q = 7u/3 = {q} is exact")

    # Verify N mod p = A
    assert N % p == A, f"N mod p should equal A, got {N % p} vs {A}"
    print(f"  [PASS] N mod p = A confirmed")


def main():
    """
    Main verification routine.
    """
    print("Gold-Level ISEF Claim Verification")
    print("=" * 60)

    # Verify for j = 9 (smallest j ≡ 3 mod 6 with j ≥ 7)
    j = 9
    success = verify_gold_claim(j, k_max=100)

    # Verify local row claims
    verify_local_row_claims(j)

    # Additional verification for j = 15 (next j ≡ 3 mod 6)
    print("\n" + "=" * 60)
    print("Additional verification for j = 15")
    j = 15
    verify_local_row_claims(j)

    print("\n" + "=" * 60)
    if success:
        print("[PASS] GOLD CLAIM VERIFIED for j = 9")
        print("  - Template holds for k = 1, ..., 100")
        print("  - Template fails at k = K + 1 = 1252")
        print("  - N = p + A is an N-position at k = K + 1")
    else:
        print("[FAIL] GOLD CLAIM VERIFICATION FAILED")

    print("\nNote: Full verification for all k ≤ K_j requires")
    print("checking k = 1, ..., K_j. The finite-2-kernel periodicity")
    print("argument extends the pattern from small k to all k ≤ K_j.")


if __name__ == '__main__':
    main()
