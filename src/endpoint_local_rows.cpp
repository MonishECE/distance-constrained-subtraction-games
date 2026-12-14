// Exact finite check of the local rows used by the endpoint-law attack.
//
// For odd j >= 7, m = 1, define
//   u = (2 + 2^(j+1)) / 3,  A = 4u - 2,  h = A/2 = 2u - 1,
//   K_j = ceil-ish formula by residue class (see below),  k* = K_j + 1,
//   p = 2k* + A + 2,  N = p + A,  C = 10u - 6,  q = floor(7u/3).
//
// This program computes full P/N rows with an exact bitset recurrence
// (Theorem A) and checks, for k = K_j and k = K_j + 1:
//   1. B(x) = { r : 1 <= r <= min(k,x), r in Q_{x-r} }  matches the
//      documented values at x = p+u and x = p+h;
//   2. the claimed affine rows Q_{C+d} for d = 0..6 at k = K_j + 1;
//   3. h in Q_{p+h} at k = K_j + 1 (makes N = p+A a winning heap,
//      contradicting the candidate template, which predicts N is P);
//   4. N mod p == A (sanity check of the template residue).
//
// Ring buffer of k+2 rows keeps memory at (k+2) * ceil(k/64) * 8 bytes.
// Usage: endpoint_local_rows <j> [<j> ...]
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <cstring>
#include <string>
using namespace std;

struct Game {
    int k;
    int words;          // uint64 words per row
    vector<vector<uint64_t>> rows; // ring buffer, index n mod ring
    int ring;
    Game(int k, int max_n) : k(k), words((k + 63) / 64), ring(k + 2) {
        rows.assign(ring, vector<uint64_t>(words, 0));
        // Q_0 = {1..k}
        for (int i = 0; i < k; ++i) rows[0][i / 64] |= (1ull << (i % 64));
    }
    static inline bool getbit(const vector<uint64_t>& row, int i) {
        return (row[i / 64] >> (i % 64)) & 1ull;
    }
    void row(int n, vector<uint64_t>& out) const { out = rows[n % ring]; }
    // Compute row n from previous rows; must be called in order.
    void compute(int n) {
        // Build bitset w of removals reaching a P-child.
        vector<uint64_t> w(words, 0);
        int limit = min(k, n);
        for (int r = 1; r <= limit; ++r) {
            if (getbit(rows[(n - r) % ring], r - 1)) w[(r - 1) / 64] |= (1ull << ((r - 1) % 64));
        }
        // Find min and max set bit positions (1-indexed removal sizes).
        int minr = -1, maxr = -1;
        for (int i = 0; i < words; ++i) if (w[i]) {
            if (minr < 0) minr = i * 64 + __builtin_ctzll(w[i]) + 1;
            maxr = i * 64 + (63 - __builtin_clzll(w[i])) + 1;
        }
        vector<uint64_t>& out = rows[n % ring];
        fill(out.begin(), out.end(), 0ull);
        if (minr < 0) { // A_n empty -> all s are P
            for (int i = 0; i < k; ++i) out[i / 64] |= (1ull << (i % 64));
            return;
        }
        int lo = max(1, maxr - 1), hi = min(k, minr + 1);
        for (int s = lo; s <= hi; ++s) out[(s - 1) / 64] |= (1ull << ((s - 1) % 64));
    }
};

static string rowstr(const vector<uint64_t>& r, int k) {
    // compact description: list set bits as 1-indexed removals
    string s;
    for (int i = 0; i < k; ++i) if ((r[i / 64] >> (i % 64)) & 1ull) {
        if (!s.empty()) s += ',';
        s += to_string(i + 1);
    }
    return s.empty() ? string("(empty)") : s;
}
static bool bit(const vector<uint64_t>& r, int i1based) {
    return (r[(i1based - 1) / 64] >> ((i1based - 1) % 64)) & 1ull;
}
static vector<int> Bset(const Game& g, int x) {
    // B(x) = { r : 1 <= r <= min(k, x), r in Q_{x-r} } -- caller must have rows <= x.
    // Here rows live in the ring, so this only works if x-r is still resident.
    // We instead compute B directly from the retained window: caller ensures
    // rows[x-r] are still valid by checking x < ring. For our use, x <= max_n and
    // x - r >= x - k >= 0, but the ring only keeps the last k+2 rows, so direct
    // reads of Q_{x-r} for older x are not guaranteed. This function is used
    // right after computing row x, when rows x-1 .. x-k are resident.
    vector<int> out;
    int limit = min(g.k, x);
    for (int r = 1; r <= limit; ++r) {
        if (g.getbit(g.rows[(x - r) % g.ring], r - 1)) out.push_back(r);
    }
    return out;
}
static string setstr(const vector<int>& v) {
    string s;
    for (size_t i = 0; i < v.size(); ++i) { if (i) s += ", "; s += to_string(v[i]); }
    return s.empty() ? string("{}") : "{" + s + "}";
}

int check_j(int j) {
    long long u = ((1LL << (j + 1)) + 2) / 3;
    long long A = 4 * u - 2;
    long long h = A / 2;                 // 2u - 1
    int res = ((j % 6) + 6) % 6;
    long long K = (11LL * (1LL << (j + 1)) + (res == 1 ? 1 : res == 3 ? -5 : 7)) / 9;
    long long C = 10 * u - 6;
    long long q = (7 * u) / 3;
    int failures = 0;

    printf("j=%d  u=%lld A=%lld h=%lld K=%lld C=%lld q=%lld  (u mod 3 = %lld)\n",
           j, u, A, h, K, C, q, u % 3);

    for (int dk = 0; dk <= 1; ++dk) {
        long long k = K + dk;
        long long p = 2 * k + A + 2;
        long long N = p + A;
        long long max_n = p + h;   // p+h >= p+u since h = 2u-1 >= u for u>=1; also >= C+7
        if ((long long)(C + 7) > max_n) max_n = C + 7;
        printf("  k=%lld (%s): p=%lld N=%lld, computing rows 0..%lld\n",
               k, dk ? "K+1" : "K", p, N, max_n);
        fflush(stdout);
        Game g((int)k, (int)max_n);
        vector<int> B_at_pu, B_at_ph;
        vector<uint64_t> rowC[8];
        bool have[8] = {false};
        for (int n = 0; n <= (int)max_n; ++n) {
            g.compute(n);
            if (n == (int)(p + u)) B_at_pu = Bset(g, n);
            if (n == (int)(p + h)) B_at_ph = Bset(g, n);
            if (n >= C && n <= C + 7) { rowC[n - C] = g.rows[n % g.ring]; have[n - C] = true; }
        }
        // Check 1: B values.
        vector<int> expect_pu;
        if (dk == 0) expect_pu = {(int)u};
        else {
            expect_pu = {(int)u};
            if (u % 3 == 0) expect_pu.push_back((int)(7 * u / 3));
            else { expect_pu.push_back((int)((7 * u) / 3)); if (7 * u % 3) expect_pu.push_back((int)((7 * u) / 3) + 1); }
            sort(expect_pu.begin(), expect_pu.end());
        }
        vector<int> got_pu = B_at_pu, got_ph = B_at_ph;
        sort(got_pu.begin(), got_pu.end()); sort(got_ph.begin(), got_ph.end());
        vector<int> expect_ph = (dk == 0) ? vector<int>{(int)u - 1, (int)h} : vector<int>{(int)h};
        sort(expect_ph.begin(), expect_ph.end());
        bool ok_pu = got_pu == expect_pu, ok_ph = got_ph == expect_ph;
        printf("    B(p+u) = %s  expected %s  -> %s\n", setstr(got_pu).c_str(), setstr(expect_pu).c_str(), ok_pu ? "PASS" : "FAIL");
        printf("    B(p+h) = %s  expected %s  -> %s\n", setstr(got_ph).c_str(), setstr(expect_ph).c_str(), ok_ph ? "PASS" : "FAIL");
        failures += !ok_pu + !ok_ph;
        // Check 2: affine rows near C (only meaningful at k = K+1).
        if (dk == 1) {
            int lo, hi, shift;
            if (u % 3 == 2 || u % 3 == 0) { lo = 0; hi = (u % 3 == 2) ? 6 : 2; shift = -4; }
            else { lo = 0; hi = 6; shift = -5; }
            int width = (u % 3 == 1) ? 2 : 2; // rows are [q-4+d, q-2+d] or [q-5+d,q-3+d]
            for (int d = lo; d <= hi; ++d) {
                int a = (int)q + shift + d, b = a + width;
                vector<uint64_t> expect(g.words, 0);
                for (int s = a; s <= b; ++s) if (s >= 1 && s <= (int)k) expect[(s - 1) / 64] |= (1ull << ((s - 1) % 64));
                bool ok = have[d] && memcmp(expect.data(), rowC[d].data(), g.words * 8) == 0;
                printf("    Q_{C+%d} = [%d,%d]  -> %s\n", d, a, b, ok ? "PASS" : "FAIL");
                failures += !ok;
            }
            if (u % 3 == 0) {
                for (int d = 3; d <= 6; ++d) {
                    bool empty = true;
                    for (int w2 = 0; w2 < g.words; ++w2) if (rowC[d][w2]) { empty = false; break; }
                    printf("    Q_{C+%d} empty     -> %s\n", d, empty ? "PASS" : "FAIL");
                    failures += !empty;
                }
            }
        }
        // Check 3+4: template obstruction at N.
        if (dk == 1) {
            vector<uint64_t> rowph = g.rows[(p + h) % g.ring];
            bool h_in = bit(rowph, (int)h);
            bool residue_ok = (N % p) == A;
            printf("    h in Q_{p+h} at k=K+1 -> %s ;  N mod p == A -> %s\n",
                   h_in ? "PASS" : "FAIL", residue_ok ? "PASS" : "FAIL");
            failures += !h_in + !residue_ok;
        }
    }
    return failures;
}

int main(int argc, char** argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s j [j ...]\n", argv[0]); return 2; }
    int failures = 0;
    for (int i = 1; i < argc; ++i) failures += check_j(atoi(argv[i]));
    printf(failures == 0 ? "ALL CHECKS PASSED\n" : "FAILURES: %d\n", failures);
    return failures == 0 ? 0 : 1;
}
