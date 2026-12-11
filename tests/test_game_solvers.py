"""Independent small examples and fixed-parameter certificate regressions."""
from pathlib import Path
import subprocess
import sys
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
sys.path.insert(0, str(ROOT / 'methodology/theorem_B'))
sys.path.insert(0, str(ROOT / 'methodology/theorem_C'))

from a14_fourth_loss_checks import run as run_a14_checks
from fast_solver import fast_interval_solver
from full_state_analysis import certify_k, direct_sg_pn
from large_scale_checks import universal_recursion
from m2_small_checks import run as run_m2_checks
from verify_hierarchy import certify as certify_regime, falsify
from verify_theorem_c import certify as certify_c
from verify_theorems_ab import certify as certify_b, interval_solver, naive_solver


def reference_solver(k, m, upto):
    """Set-based legal-move recursion written independently of the solvers."""
    if k < 1 or m < 0 or upto < 0:
        raise ValueError('invalid game parameters')
    rows = [frozenset(range(1, k + 1))]
    starts = [True]
    for n in range(1, upto + 1):
        potential = {r for r in range(1, min(k, n) + 1) if r in rows[n-r]}
        starts.append(not potential)
        if not potential:
            rows.append(frozenset(range(1, k + 1)))
        else:
            rows.append(frozenset(
                s for s in range(1, k + 1)
                if all(abs(r-s) <= m for r in potential)))
    return rows, starts


def as_sets(rows):
    return [frozenset(s for s in range(1, max(1, row.bit_length()) + 1)
                      if row & (1 << (s-1))) for row in rows]


def alive_run_starts(bits):
    return [n for n in range(1, len(bits))
            if bits[n] and (n == 0 or not bits[n-1])]


class GameRuleTests(unittest.TestCase):
    def test_terminal_and_initial_heap_edges(self):
        for k in range(1, 9):
            for m in range(5):
                rows, starts = reference_solver(k, m, k)
                self.assertEqual(rows[0], frozenset(range(1, k+1)))
                self.assertTrue(starts[0])
                self.assertEqual(starts[1:], [False] * k)  # remove the whole heap
                for solver in (interval_solver, naive_solver, fast_interval_solver):
                    produced_rows, produced_starts = solver(k, m, k)
                    self.assertEqual(as_sets(produced_rows), rows)
                    self.assertEqual(produced_starts, starts)

    def test_hand_computed_games(self):
        # k=1,m=0: the only first move wins immediately; every n>0 is N.
        _, starts = reference_solver(1, 0, 8)
        self.assertEqual(starts, [True] + [False] * 8)
        # k=2,m=0: direct play gives P exactly at 0,3,6,9 in this range.
        _, starts = reference_solver(2, 0, 9)
        self.assertEqual(starts, [True, False, False, True, False, False,
                                  True, False, False, True])
        # k=5,m=1 after s=3: only r=1 and r=5 satisfy |r-s|>1.
        legal = [r for r in range(1, 6) if abs(r-3) > 1]
        self.assertEqual(legal, [1, 5])
        self.assertEqual([r for r in legal if abs(r-3) <= 1], [])

    def test_independent_interval_formula_and_implementations(self):
        for k in range(1, 7):
            for m in range(4):
                expected_rows, expected_starts = reference_solver(k, m, 40)
                outputs = [interval_solver(k, m, 40), naive_solver(k, m, 40),
                           fast_interval_solver(k, m, 40), direct_sg_pn(k, 40, m)]
                for produced_rows, produced_starts in outputs:
                    self.assertEqual(produced_starts, expected_starts, (k, m))
                    self.assertEqual(as_sets(produced_rows), expected_rows, (k, m))
                for row in expected_rows:
                    if row and len(row) < k:
                        self.assertLessEqual(len(row), 2*m+1)
                        self.assertEqual(row, frozenset(range(min(row), max(row)+1)))

    def test_invalid_parameters_are_rejected(self):
        for solver in (interval_solver, naive_solver, fast_interval_solver):
            for args in ((0, 1, 10), (1, -1, 10), (1, 1, -1)):
                with self.subTest(solver=solver.__name__, args=args):
                    with self.assertRaises(ValueError):
                        solver(*args)
        with self.assertRaises(ValueError):
            direct_sg_pn(0, 10)


class TheoremCertificateTests(unittest.TestCase):
    def test_theorem_b_representative_certificate(self):
        record = certify_b(58)
        self.assertEqual((record['period'], record['window_start'],
                          record['bridge_through_inclusive']), (204, 58, 319))
        self.assertEqual(record['least_start_period'], 204)

    def test_theorem_c_recursion_and_run_starts(self):
        bits = universal_recursion(300)
        expected = [6, 8, 14, 22, 30, 54, 86, 118, 214]
        self.assertEqual(alive_run_starts(bits[:215]), expected)
        rows, _ = fast_interval_solver(300, 1, 300)
        self.assertEqual(list(bits), [int(bool(row)) for row in rows])
        record = certify_c(42)
        self.assertEqual((record['candidate_period'], record['least_start_period']),
                         (140, 140))

    def test_theorem_d_is_the_a214_hierarchy_regime(self):
        lower = certify_regime(170, 214)
        self.assertEqual((lower['period'], lower['window_start'], lower['bridge']),
                         (556, 444, 1169))
        collapse = certify_regime(213, 214)
        self.assertEqual(collapse['least_start_period'], 214)

    def test_boundary_counterexamples(self):
        for k, a, expected in ((41, 54, 42), (54, 54, 54), (79, 86, 492),
                               (169, 214, 170), (214, 214, 214)):
            with self.subTest(k=k, A=a):
                self.assertEqual(falsify(k, a), expected)

    def test_a14_fourth_loss_and_k13_full_state_period(self):
        report = run_a14_checks()
        self.assertEqual([row['first_four_positive_losses'] for row in report['records']],
                         [[14, 25, 36, 47], [14, 26, 38, 52],
                          [14, 27, 40, 53], [14, 28, 42, 56]])
        certificate = report['additional_k13_template_certificate']
        self.assertEqual(certificate['full_state_period'], 210)
        self.assertEqual(certificate['least_start_period'], 14)
        self.assertEqual(certificate['bridge_through_inclusive'], 222)

    def test_m2_scan_reproduction_and_bounded_certificates(self):
        report = run_m2_checks()
        self.assertEqual(report['scan_records_reproduced'], 14)
        self.assertEqual(report['fixed_k_certificates'], 8)
        records = {row['k']: row for row in report['records']}
        self.assertEqual(records[10]['full_state_period'], 11)
        self.assertEqual(records[11]['residues'], [0, 13, 25, 37, 49])
        self.assertEqual(records[12]['full_state_period'], 52)
        self.assertFalse(records[4]['fixed_k_certificate'])

    def test_full_state_certificate_rejects_corrupted_start_data(self):
        import full_state_analysis
        rows, starts = full_state_analysis.boolean_solver(58, 1000, 1)
        starts[86] = not starts[86]
        with mock.patch.object(full_state_analysis, 'boolean_solver', return_value=(rows, starts)):
            with self.assertRaisesRegex(RuntimeError, 'Starting-position formula failed'):
                full_state_analysis.certify_k(58, sg_crosscheck=False)

    def test_fast_crosscheck_rejects_optimized_python(self):
        result = subprocess.run(
            [sys.executable, '-O', str(ROOT / 'src/fast_solver.py'), '--crosscheck'],
            cwd=ROOT, capture_output=True, text=True, timeout=30)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Verification requires assertions', result.stderr)
        self.assertNotIn('crosschecks passed', result.stdout)


if __name__ == '__main__':
    unittest.main()
