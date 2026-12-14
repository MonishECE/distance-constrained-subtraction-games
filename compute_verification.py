#!/usr/bin/env python3
"""
Computational verification of the Stage 3 row-interval claim for j = 9.

Verify that for k = 1, 2, ..., 100:
  r(n) = P  ⇔  n mod (2k + 1366) ∈ {0, 1366, k + 1367}

where r(n) is the universal sequence from Theorem A:
  r(0) = P
  r(2m) = 1 − r(m)
  r(2m+1) = 1 − max{r(m), r(m+1)}
"""

def compute_universal_sequence(max_n):
    """Compute r(n) for n = 0, 1, ..., max_n using the universal recurrence."""
    r = [None] * (max_n + 1)
    r[0] = False  # P-position = False, N-position = True (convention)
    
    for n in range(1, max_n + 1):
        limit = min(n,  # this depends on k, but we compute the raw universal sequence
                     # actually the universal sequence is independent of k;
            # it's the base sequence for the subtraction game
            # Let me just compute r(2m) and r(2m+1) using the recurrences
            pass
    
    # Actually, the universal sequence r(n) is defined by the recurrences:
    # r(0) = P
    # r(2m) = 1 − r(m)
    # r(2m+1) = 1 − max{r(m), r(m+1)}
    # where P = previous player wins (P-position), N = next player wins (N-position)
    # Let's use False for P and True for N
    
    r[0] = False  # P-position
    for n in range(1, max_n + 1):
        if n % 2 == 0:
            m = n // 2
            r[n] = not r[m]  # r(2m) = 1 - r(m)
        else:
            m = (n - 1) // 2
            r[n] = not max(r[m], r[m + 1])  # r(2m+1) = 1 - max{r(m), r(m+1)}
    
    return r


def verify_template(k, max_n, r):
    """Verify the template claim for a given k up to max_n."""
    M = 2 * k + 1366
    residues = {0, 1366, k + 1367}
    
    results = []
    all_pass = True
    
    for n in range(0, max_n + 1):
        in_template = (n % M) in residues
        is_P = (r[n] == False)  # r[n] = False means P-position
        
        match = in_template == is_P
        if not match:
            all_pass = False
        
        results.append({
            'n': n,
            'in_template': in_template,
            'is_P': is_P,
            'match': match,
            'n_mod_M': n % M,
            'r_value': 'P' if not r[n] else 'N'
        })
    
    return all_pass, results


def main():
    # We need to compute r(n) up to max_n = max M(k) for k = 1..100
    # M(k) = 2k + 1366, so max M(100) = 2*100 + 1366 = 1566
    # But we also need r(n) for n up to M(k) for each k, and the recurrence
    # depends on smaller values, so we compute up to the maximum needed.
    
    max_k = 100
    max_M = 2 * max_k + 1366  # 1566
    # But we also need r(n) for n up to max_M, and the recurrence uses
    # values at n/2, so we need up to max_M
    
    r = compute_universal_sequence(max_M)
    
    all_pass = True
    failed_k = []
    
    for k in range(1, max_k + 1):
        M = 2 * k + 1366
        max_n = M  # verify up to one full modulus cycle
        pass_k, results = verify_template(k, max_n, r)
        
        if not pass_k:
            all_pass = False
            failed_k.append(k)
            print(f"k = {k}: FAILED")
            # Show first few mismatches
            mismatches = [res for res in results if not res['match']]
            for m in mismatches[:5]:
                print(f"  n = {m['n']}: n mod M = {m['n_mod_M']}, in_template = {m['in_template']}, is_P = {m['is_P']}, r(n) = {m['r_value']}")
        else:
            print(f"k = {k}: PASSED")
    
    print()
    if all_pass:
        print(f"ALL k = 1, ..., {max_k} PASSED the template verification.")
    else:
        print(f"FAILED for k = {failed_k}")


if __name__ == '__main__':
    main()