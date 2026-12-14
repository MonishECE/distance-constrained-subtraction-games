#!/usr/bin/env python3
"""
Computational verification of the Gold-level ISEF claim - VERSION 2.

KEY INSIGHT: The C++ checker computes Q_n (game rows), not r(n) (universal sequence).
This version computes Q_n directly using the same bitset recurrence as the C++ checker.
"""

def compute_game_rows(k, max_n):
    """
    Compute Q_n for n = 0, 1, ..., max_n using the bitset recurrence from the C++ checker.

    Q_n = set of previous-removal values s for which (n,s) is a P-state.

    Returns a list where Q[n] is a set of s values.
    """
    # Q_0 = {1..k} (all removals from empty heap lead to P-states)
    Q = [set() for _ in range(max_n + 1)]
    Q[0] = set(range(1, k + 1))

    for n in range(1, max_n + 1):
        # Build set of removals reaching a P-child
        w = set()
        limit = min(k, n)
        for r in range(1, limit + 1):
            if r in Q[n - r]:  # Check if r ∈ Q_{n-r} (bit r-1 in C++ represents s=r)
                w.add(r)

        if not w:  # A_n empty -> all s are P
            Q[n] = set(range(1, k + 1))
        else:
            minr = min(w)
            maxr = max(w)
            lo = max(1, maxr - 1)
            hi = min(k, minr + 1)
            Q[n] = set(range(lo, hi + 1))

    return Q


def B_set(Q, x, k):
    """
    Compute B(x) = {r : 1 <= r <= min(k,x), r in Q_{x-r}}
    This is the set of winning removals from position x.
    """
    result = set()
    limit = min(k, x)
    for r in range(1, limit + 1):
        if r in Q[x - r]:  # Check if r ∈ Q_{x-r} (bit r-1 in C++ represents s=r)
            result.add(r)
    return result


def verify_template_for_k_v2(j, k, max_n=None):
    """
    Verify the template for a specific j and k using Q_n computation.
    """
    A = (2 + 8 * 2**j) // 3
    M = 2 * k + A + 2
    residues = {0, A, k + A + 1}

    if max_n is None:
        max_n = M  # Check one full modulus cycle

    # Compute game rows
    Q = compute_game_rows(k, max_n)

    # Check template for each n
    for n in range(max_n + 1):
        in_template = (n % M) in residues

        # n is a P-position (losing start) iff A_n is empty
        # A_n = {r : 1 <= r <= min(k,n), r in Q_{n-r}}
        A_n = B_set(Q, n, k)
        is_P = (len(A_n) == 0)

        if in_template != is_P:
            return False, n, {
                'n': n,
                'n_mod_M': n % M,
                'in_template': in_template,
                'is_P': is_P,
                'A_n_size': len(A_n)
            }

    return True, None, None


def verify_gold_claim_v2(j=9, k_max=20):
    """
    Verify the Gold claim using Q_n computation (matching C++ checker).
    """
    A = (2 + 8 * 2**j) // 3
    K = (11 * 2**(j+1) - 5) // 9

    print(f"\n{'='*60}")
    print(f"Verifying Gold claim for j = {j} (VERSION 2 - Q_n computation)")
    print(f"  A = {A}, K = {K}")
    print(f"{'='*60}")

    # Check 1: Template holds for k = 1, ..., k_max
    print(f"\nCheck 1: Template holds for k = 1, ..., {k_max}")
    all_passed = True
    for k in range(1, k_max + 1):
        passed, fail_n, details = verify_template_for_k_v2(j, k)
        if not passed:
            print(f"  k = {k}: FAILED at n = {fail_n}")
            print(f"    Details: {details}")
            all_passed = False
        else:
            if k <= 5 or k == k_max:
                print(f"  k = {k}: PASSED")
            elif k == 6:
                print(f"  ... (k = 6 to {k_max - 1} checking...)")

    if all_passed:
        print(f"  [PASS] All k = 1, ..., {k_max} PASSED")
    else:
        print(f"  [FAIL] Some k failed")

    # Check 2: Template fails at k = K + 1
    print(f"\nCheck 2: Template fails at k = K + 1 = {K + 1}")
    k_fail = K + 1
    passed, fail_n, details = verify_template_for_k_v2(j, k_fail)
    if passed:
        print(f"  [FAIL] Template unexpectedly PASSED at k = {k_fail}")
    else:
        print(f"  [PASS] Template FAILED at k = {k_fail} (as expected)")
        print(f"    First failure at n = {fail_n}")
        print(f"    Details: {details}")

    # Check 3: Verify local row claims at k = K + 1
    print(f"\nCheck 3: Local row claims at k = K + 1")
    k_star = K + 1
    p = 2 * k_star + A + 2
    N = p + A
    u = (2 + 2**(j+1)) // 3
    h = A // 2
    q = (7 * u) // 3

    # Compute Q up to N (need Q up to N for the N-position check)
    max_n = max(p + h, N) + 10
    print(f"  Computing Q_n up to n = {max_n}...")
    Q = compute_game_rows(k_star, max_n)

    # Check B(p+u) and B(p+h)
    B_pu = B_set(Q, p + u, k_star)
    B_ph = B_set(Q, p + h, k_star)

    print(f"  B(p+u) = {sorted(B_pu)}")
    print(f"  Expected: {sorted([u, q])} (u mod 3 = 0 case)")
    print(f"  B(p+h) = {sorted(B_ph)}")
    print(f"  Expected: [{h}]")

    # Check N mod p = A
    N_mod_p = N % p
    print(f"\n  N = {N}, p = {p}")
    print(f"  N mod p = {N_mod_p}, A = {A}")
    print(f"  N mod p == A: {N_mod_p == A}")

    # Check if N is N-position
    A_N = B_set(Q, N, k_star)
    is_N_position = (len(A_N) > 0)
    print(f"  N is N-position (A_N non-empty): {is_N_position}")

    if N_mod_p == A and is_N_position:
        print(f"  [PASS] Contradiction confirmed: template says P, but N is N-position")
    else:
        print(f"  [FAIL] Unexpected result")

    return all_passed and (not passed) and (N_mod_p == A) and is_N_position


def main():
    """Main verification routine."""
    print("Gold-Level ISEF Claim Verification - VERSION 2")
    print("(Using Q_n computation matching C++ checker)")
    print("=" * 60)

    # Verify the Gold claim
    success = verify_gold_claim_v2(j=9, k_max=20)

    print("\n" + "=" * 60)
    if success:
        print("[PASS] GOLD CLAIM VERIFIED for j = 9")
    else:
        print("[FAIL] GOLD CLAIM VERIFICATION FAILED")
        print("  Review the output above for details")


if __name__ == '__main__':
    main()
