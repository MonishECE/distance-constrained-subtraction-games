"""Interrupted-checkpoint recovery and malformed-evidence regressions."""
import csv
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
import verify_j13


def load_overlay():
    path = (ROOT / 'DCSG Research Update/research/phase07/tests/'
            'replay_full_hierarchy.py')
    spec = importlib.util.spec_from_file_location('overlay_replay', path)
    module = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(path.parent))
    try:
        spec.loader.exec_module(module)
    finally:
        sys.path.remove(str(path.parent))
    return module


def root_record():
    a, k, t = 13654, 10922, 0
    p = 2*k+a+2
    return {'k': k, 'A': a, 'period': p, 'window_start': t,
            'bridge': t+k+p-1, 'least_start_period': p,
            'max_n_checked': 4*p+2*k+10}


def overlay_record():
    record = root_record()
    return {'status': 'PASS', 'A': record['A'], 'k': record['k'],
            'p': record['period'], 't': 0, 'bridge': record['bridge']}


class CheckpointRecoveryTests(unittest.TestCase):
    def test_root_preserves_valid_unterminated_record(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / 'checkpoint.jsonl'
            record = root_record()
            path.write_text(json.dumps(record), encoding='utf-8')
            with mock.patch.object(verify_j13, 'CHECKPOINT', path):
                done = verify_j13.load_done()
            self.assertEqual(done[(record['A'], record['k'])], record)
            self.assertTrue(path.read_bytes().endswith(b'\n'))

    def test_root_discards_only_an_incomplete_final_record(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / 'checkpoint.jsonl'
            record = root_record()
            path.write_text(json.dumps(record) + '\n{"k":109', encoding='utf-8')
            with mock.patch.object(verify_j13, 'CHECKPOINT', path):
                done = verify_j13.load_done()
            self.assertEqual(len(done), 1)
            self.assertEqual(path.read_text(encoding='utf-8'), json.dumps(record) + '\n')

    def test_root_rejects_malformed_interior_duplicate_and_bad_metadata(self):
        record = root_record()
        cases = ['{bad}\n' + json.dumps(record) + '\n',
                 json.dumps(record) + '\n' + json.dumps(record) + '\n',
                 json.dumps({**record, 'period': 1})]
        for text in cases:
            with self.subTest(text=text[:30]), tempfile.TemporaryDirectory() as td:
                path = Path(td) / 'checkpoint.jsonl'
                path.write_text(text, encoding='utf-8')
                with mock.patch.object(verify_j13, 'CHECKPOINT', path):
                    with self.assertRaises((ValueError, json.JSONDecodeError)):
                        verify_j13.load_done()

    def test_cached_records_must_match_published_evidence(self):
        record = root_record()
        with tempfile.TemporaryDirectory() as td:
            out_csv = Path(td) / 'regime_hierarchy_j13.csv'
            with out_csv.open('w', newline='', encoding='utf-8') as handle:
                writer = csv.DictWriter(handle, fieldnames=list(record))
                writer.writeheader()
                writer.writerow(record)
            summary = Path(td) / 'regime_hierarchy_j13_summary.json'
            summary.write_text(json.dumps({
                'certificate_csv_sha256': hashlib.sha256(out_csv.read_bytes()).hexdigest()}),
                encoding='utf-8')
            done = {(record['A'], record['k']): record}
            self.assertEqual(verify_j13.validate_against_published(done, set(), out_csv), 1)
            corrupted = dict(record, window_start=1)
            with self.assertRaisesRegex(RuntimeError, 'do not match published evidence'):
                verify_j13.validate_against_published({(record['A'], record['k']): corrupted},
                                                      set(), out_csv)
            out_csv.unlink()
            with self.assertRaisesRegex(RuntimeError, 'require the published CSV'):
                verify_j13.validate_against_published(done, set(), out_csv)
            self.assertEqual(verify_j13.validate_against_published(done, set(done), out_csv), 0)

    def test_overlay_has_the_same_tail_recovery(self):
        overlay = load_overlay()
        record = overlay_record()
        expected = {(record['A'], record['k'])}
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / 'checkpoint.jsonl'
            path.write_text(json.dumps(record), encoding='utf-8')
            done, errors = overlay.read_checkpoint(path, expected)
            self.assertFalse(errors)
            self.assertEqual(len(done), 1)
            path.write_text(json.dumps(record) + '\n{"A":136', encoding='utf-8')
            done, errors = overlay.read_checkpoint(path, expected)
            self.assertFalse(errors)
            self.assertEqual(len(done), 1)
            self.assertEqual(path.read_text(encoding='utf-8'), json.dumps(record) + '\n')


if __name__ == '__main__':
    unittest.main()
