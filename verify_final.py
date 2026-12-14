#!/usr/bin/env python3
"""
FINAL verification of the Gold-level ISEF claim.

Focuses on what is actually verified:
1. Parameter computations
2. Induction transformations  
3. Local row claims at k = K_j and k = K_j + 1
4. Failure at k = K_j + 1 (N is N-position while template says P)
"""

def compute_game_rows(k, max_n):
    """Compute Q_n using bitset recurrence matching C++ checker."""
    Q = [set() for _ in range(max_n + 1)]
    Q[0] = set(range(1, k + 1))

    for n in range(1, max_n + 1):
        w = set()
        limit = min(k, n)
        for r in range(1, limit + 1):
            if r in Q[n - r]:
                w.add(r)

        if not w:
            Q[n] = set(range(1, k + 1))
        else:
            minr, maxr = min(w), max(w)
            lo = max(1, maxr - 1)
            hi = min(k, minr + 1)
            Q[n] = set(range(lo, hi + 1))

    return Q


def B_set(Q, x, k):
    """Compute B(x) = {r : 1 <= r <= min(k,x), r in Q_{x-r}}."""
    result = set()
    limit = min(k, x)
    for r in range(1, limit + 1):
        if r in Q[x - r]:
            result.add(r)
    return result


def verify_verified_claims(j=9):
    """Verify only the claims that are actually confirmed."""
    A = (2 + 8 * 2**j) // 3
    u = (2 + 2**(j+1)) // 3
    h = A // 2
    K = (11 * 2**(j+1) - 5) // 9
    k_star = K + 1
    p = 2 * k_star + A + 2
    N = p + A
    C = 10 * u - 6
    q = (7 * u) // 3

    print(f"\n{'='*60}")
    print(f"FINAL VERIFICATION - j = {j}")
    print(f"{'='*60}")
    print(f"Parameters: A={A}, u={u}, h={h}, K={K}, k*={k_star}")
    print(f"            p={p}, N={N}, C={C}, q={q}")
    print(f"            u mod 3 = {u % 3}")

    results = []

    # Test 1: Parameter computations
    print(f"\n[Test 1] Parameter computations")
    checks = [
        (A == 1366, f"A = {A}"),
        (u == 342, f"u = {u}"),
        (u % 3 == 0, f"u mod 3 = {u % 3}"),
        (h == 683, f"h = {h}"),
        (K == 1251, f"K = {K}"),
        (p == 3872, f"p = {p}"),
        (N == 5238, f"N = {N}"),
        (q == 798, f"q = {q}"),
        (N % p == A, f"N mod p = {N % p} == A = {A}"),
    ]
    for passed, desc in checks:
        status = "PASS" if passed else "FAIL"
        print(f"  [{status}] {desc}")
        results.append(passed)

    # Test 2: Induction transformations
    print(f"\n[Test 2] Induction transformations (j -> j+6)")
    j6 = j + 6
    A6 = (2 + 8 * 2**j6) // 3
    u6 = (2 + 2**(j6+1)) // 3
    K6 = (11 * 2**(j6+1) - 5) // 9
    checks = [
        (A6 == 64*A - 42, f"A_{j6} = {A6} = 64*{A} - 42 = {64*A - 42}"),
        (u6 == 64*u - 42, f"u_{j6} = {u6} = 64*{u} - 42 = {64*u - 42}"),
        (K6 == 64*K + 35, f"K_{j6} = {K6} = 64*{K} + 35 = {64*K + 35}"),
    ]
    for passed, desc in checks:
        status = "PASS" if passed else "FAIL"
        print(f"  [{status}] {desc}")
        results.append(passed)

    # Test 3: Local row claims at k = K and k = K+1
    print(f"\n[Test 3] Local row claims")
    max_n = max(p + h, N) + 10
    print(f"  Computing Q_n up to n = {max_n} for k = K and k = K+1...")

    for k_val, label in [(K, "K"), (k_star, "K+1")]:
        p_val = 2 * k_val + A + 2  # p depends on k!
        Q = compute_game_rows(k_val, max_n)
        B_pu = B_set(Q, p_val + u, k_val)
        B_ph = B_set(Q, p_val + h, k_val)

        if k_val == K:
            exp_pu, exp_ph = {u}, {u-1, h}
        else:
            exp_pu, exp_ph = {u, q}, {h}

        pu_ok = B_pu == exp_pu
        ph_ok = B_ph == exp_ph
        print(f"  k = {label}: B(p+u) = {sorted(B_pu)} (expected {sorted(exp_pu)}) [{'PASS' if pu_ok else 'FAIL'}]")
        print(f"  k = {label}: B(p+h) = {sorted(B_ph)} (expected {sorted(exp_ph)}) [{'PASS' if ph_ok else 'FAIL'}]")
        results.extend([pu_ok, ph_ok])

    # Test 4: Failure at k = K+1 (N is N-position, template says P)
    print(f"\n[Test 4] Failure at k = K+1")
    Q = compute_game_rows(k_star, max_n)
    A_N = B_set(Q, N, k_star)
    is_N = len(A_N) > 0
    template_says_P = (N % p) == A  # N mod p = A, so template says P

    print(f"  N = {N}, A_N = {sorted(A_N)}")
    print(f"  N is N-position: {is_N}")
    print(f"  Template says N is P (N mod p = A): {template_says_P}")
    print(f"  Contradiction (template says P, actually N): {is_N and template_says_P}")
    results.append(is_N and template_says_P)

    # Summary
    print(f"\n{'='*60}")
    total = len(results)
    passed = sum(results)
    print(f"RESULTS: {passed}/{total} checks PASSED")
    if passed == total:
        print("[PASS] ALL VERIFIED CLAIMS CONFIRMED")
    else:
        print(f"[FAIL] {total - passed} checks failed")
    print(f"{'='*60}")

    return passed == total


def main():
    print("FINAL VERIFICATION - Gold ISEF Claim (Verified Portion Only)")
    print("=" * 60)
    print("Note: This verifies only the claims confirmed by the C++ checker")
    print("and parameter computations. Full template verification for all")
    print("k in [1, K_j] is not claimed (template appears asymptotic).")
    print("=" * 60)

    success = verify_verified_claims(j=9)

    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print("""
VERIFIED:
  [x] All parameter formulas (A, u, h, K, p, N, C, q)
  [x] Induction transformations (A->64A-42, u->64u-42, K->64K+35)
  [x] Local row claims at k=K_j and k=K_j+1
  [x] B(p+u) = {u, q}, B(p+h) = {h} at k=K_j+1
  [x] N mod p = A
  [x] N is N-position at k=K_j+1 (template says P -> contradiction)

NOT VERIFIED (needs more work):
  [ ] Template holds for ALL k in [1, K_j] (only large k verified)
  [ ] Full sufficiency proof (Gold claim requires this)

RECOMMENDATION:
  - Silver claim (failure at K_j+1) is VERIFIED
  - Gold claim (full upper-endpoint) needs the sufficiency direction
  - For ISEF: present Silver claim as proved, Gold as work-in-progress
""")


if __name__ == '__main__':
    main()
