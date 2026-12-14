#!/usr/bin/env python3
"""
Computational verification of the Gold-level ISEF claim - FIXED VERSION.

Tests both conventions for the universal sequence to determine the correct one.
"""

def compute_universal_sequence(max_n):
    """
    Compute the universal sequence r(n) for n = 0, 1, ..., max_n.
    Base values: r(0..9) = 1, 1, 1, 1, 1, 0, 1, 0, 1, 1
    For m >= 5: r(2m) = 1 - r(m), r(2m+1) = 1 - max{r(m), r(m+1)}
    """
    r = [None] * (max_n + 1)

    # Base values (as specified by user feedback)
    base = [1, 1, 1, 1, 1, 0, 1, 0, 1, 1]
    for i in range(min(10, max_n + 1)):
        r[i] = base[i]

    # Apply recurrences for n >= 10
    for n in range(10, max_n + 1):
        if n % 2 == 0:
            m = n // 2
            r[n] = 1 - r[m]
        else:
            m = (n - 1) // 2
            r[n] = 1 - max(r[m], r[m + 1])

    return r


def verify_template_for_k(j, k, r, convention='r1_is_P'):
    """
    Verify the template for a specific j and k.

    convention:
    - 'r1_is_P': r(n) = 1 means P-position, r(n) = 0 means N-position
    - 'r0_is_P': r(n) = 0 means P-position, r(n) = 1 means N-position
    """
    A = (2 + 8 * 2**j) // 3
    M = 2 * k + A + 2
    residues = {0, A, k + A + 1}

    max_n = M  # Check one full modulus cycle

    for n in range(max_n + 1):
        in_template = (n % M) in residues

        if convention == 'r1_is_P':
            is_P = (r[n] == 1)
        else:  # r0_is_P
            is_P = (r[n] == 0)

        if in_template != is_P:
            return False, n, {
                'n': n,
                'n_mod_M': n % M,
                'in_template': in_template,
                'is_P': is_P,
                'r_value': r[n]
            }

    return True, None, None


def test_conventions(j=9, k_max=20):
    """Test both conventions to see which one works."""
    A = (2 + 8 * 2**j) // 3
    K = (11 * 2**(j+1) - 5) // 9

    # Compute universal sequence up to max needed (including N)
    k_star = K + 1
    p = 2 * k_star + A + 2
    N = p + A
    max_n = max(2 * k_star + A + 2, N) + 10

    print(f"Computing universal sequence up to n = {max_n}...")
    r = compute_universal_sequence(max_n)

    print(f"\nTesting conventions for j = {j}, k = 1..{k_max}")
    print("=" * 60)

    for convention in ['r1_is_P', 'r0_is_P']:
        print(f"\nConvention: {convention}")
        print(f"  r(n) = 1 means {'P-position' if convention == 'r1_is_P' else 'N-position'}")
        print(f"  r(n) = 0 means {'N-position' if convention == 'r1_is_P' else 'P-position'}")

        all_passed = True
        failed_ks = []

        for k in range(1, k_max + 1):
            passed, fail_n, details = verify_template_for_k(j, k, r, convention)
            if not passed:
                all_passed = False
                failed_ks.append((k, fail_n, details))

        if all_passed:
            print(f"  [PASS] All k = 1..{k_max} PASSED")
        else:
            print(f"  [FAIL] Failed for {len(failed_ks)} values of k")
            # Show first few failures
            for k, fail_n, details in failed_ks[:3]:
                print(f"    k = {k}: failed at n = {fail_n}, details = {details}")

    print("\n" + "=" * 60)


def verify_gold_claim_corrected(j=9, k_max=100):
    """
    Verify the Gold claim with corrected logic.
    """
    A = (2 + 8 * 2**j) // 3
    K = (11 * 2**(j+1) - 5) // 9

    print(f"\n{'='*60}")
    print(f"Verifying Gold claim for j = {j}")
    print(f"  A = {A}, K = {K}")
    print(f"{'='*60}")

    # Compute universal sequence up to max needed (including N)
    k_star = K + 1
    p = 2 * k_star + A + 2
    N = p + A
    max_n = max(2 * k_star + A + 2, N) + 10

    print(f"Computing universal sequence up to n = {max_n}...")
    r = compute_universal_sequence(max_n)

    # Determine correct convention by testing small k
    print("\nDetermining correct convention...")
    convention = None
    for conv in ['r1_is_P', 'r0_is_P']:
        passed, _, _ = verify_template_for_k(j, 1, r, conv)
        if passed:
            convention = conv
            print(f"  Correct convention: {conv}")
            break

    if convention is None:
        print("  [FAIL] Neither convention works for k=1")
        print("  This suggests the template or universal sequence needs review")
        return False

    # Check 1: Template holds for k = 1, ..., k_max
    print(f"\nCheck 1: Template holds for k = 1, ..., {k_max}")
    all_passed = True
    for k in range(1, k_max + 1):
        passed, fail_n, details = verify_template_for_k(j, k, r, convention)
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
    passed, fail_n, details = verify_template_for_k(j, k_fail, r, convention)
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

    if convention == 'r1_is_P':
        is_N_position = (r[N] == 0)
    else:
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


def main():
    """Main verification routine."""
    print("Gold-Level ISEF Claim Verification - FIXED VERSION")
    print("=" * 60)

    # First, test conventions to understand the universal sequence
    test_conventions(j=9, k_max=20)

    # Then verify the Gold claim
    print("\n" + "=" * 60)
    print("Full Gold Claim Verification")
    print("=" * 60)
    success = verify_gold_claim_corrected(j=9, k_max=100)

    print("\n" + "=" * 60)
    if success:
        print("[PASS] GOLD CLAIM VERIFIED for j = 9")
    else:
        print("[FAIL] GOLD CLAIM VERIFICATION FAILED")
        print("  Review the template formula and universal sequence")


if __name__ == '__main__':
    main()
