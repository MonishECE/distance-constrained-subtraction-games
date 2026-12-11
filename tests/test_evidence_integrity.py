"""Corruption and reproduction tests for stored research evidence."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from audit_hierarchy_replay import audit
from evidence_manifest import check_manifest, write_manifest
from verify_package import canonical_json


class EvidenceIntegrityTests(unittest.TestCase):
    def test_manifest_detects_changed_missing_and_extra_evidence(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            target = root / 'data/certificates/example.csv'
            target.parent.mkdir(parents=True)
            target.write_bytes(b'k,A\n42,54\n')
            self.assertEqual(write_manifest(root), 1)
            self.assertEqual(check_manifest(root), 1)
            target.write_bytes(b'k,A\n42,55\n')
            with self.assertRaisesRegex(RuntimeError, 'changed='):
                check_manifest(root)
            target.write_bytes(b'k,A\n42,54\n')
            extra = root / 'results/affine/extra.json'
            extra.parent.mkdir(parents=True)
            extra.write_text('{}', encoding='utf-8')
            with self.assertRaisesRegex(RuntimeError, 'unexpected='):
                check_manifest(root)
            extra.unlink()
            (root / 'data/SHA256SUMS.txt').unlink()
            with self.assertRaisesRegex(RuntimeError, 'Missing evidence manifest'):
                check_manifest(root)

    def test_manifest_json_hashes_ignore_newlines_but_not_values(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            target = root / 'data/certificates/example.json'
            target.parent.mkdir(parents=True)
            target.write_bytes(b'{"a":1,"b":[2,3]}\n')
            write_manifest(root)
            target.write_bytes(b'{\r\n  "b": [2, 3],\r\n  "a": 1\r\n}\r\n')
            self.assertEqual(check_manifest(root), 1)
            target.write_text('{"a":2,"b":[2,3]}', encoding='utf-8')
            with self.assertRaisesRegex(RuntimeError, 'changed='):
                check_manifest(root)

    def test_json_comparison_is_semantic_but_not_permissive(self):
        with tempfile.TemporaryDirectory() as td:
            left = Path(td) / 'left.json'
            right = Path(td) / 'right.json'
            left.write_bytes(b'{\r\n  "a": 1,\r\n  "b": [2, 3]\r\n}\r\n')
            right.write_bytes(b'{"b":[2,3],"a":1}\n')
            self.assertEqual(canonical_json(left), canonical_json(right))
            right.write_text('{"b":[2,3],"a":2}', encoding='utf-8')
            self.assertNotEqual(canonical_json(left), canonical_json(right))
            right.write_text('{invalid', encoding='utf-8')
            with self.assertRaises(json.JSONDecodeError):
                canonical_json(right)
            right.write_text('{"a":1,"a":1}', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'Duplicate JSON key'):
                canonical_json(right)
            right.write_text('{"a":NaN}', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'Non-standard JSON'):
                canonical_json(right)

    def test_full_cpp_replay_matches_and_corruption_is_detected(self):
        replay = (ROOT / 'DCSG Research Update/research/phase07/artifacts/'
                  'full_hierarchy_cpp_certificates.jsonl')
        report = audit(ROOT, replay)
        self.assertEqual(report['certificates'], 10323)
        self.assertEqual(report['j13'], 7740)
        records = [json.loads(line) for line in replay.read_text(encoding='utf-8').splitlines()
                   if line.strip()]
        records[17]['bridge'] += 1
        with tempfile.TemporaryDirectory() as td:
            changed = Path(td) / 'changed.jsonl'
            changed.write_text(''.join(json.dumps(row) + '\n' for row in records), encoding='utf-8')
            with self.assertRaisesRegex(RuntimeError, 'Replay/published mismatch'):
                audit(ROOT, changed)

    def test_collapse_replay_requires_complete_typed_evidence(self):
        archived = (ROOT / 'DCSG Research Update/research/phase07/artifacts/'
                    'full_hierarchy_cpp_certificates.jsonl')
        records = [json.loads(line) for line in archived.read_text(encoding='utf-8').splitlines()
                   if line.strip()]
        collapse = json.loads((ROOT / 'data/certificates/collapse_checks.json').read_text())
        groups = {30: 3, 118: 5, 470: 7, 1878: 9, 7510: 11, 30038: 13}
        for index, row in enumerate(collapse['records'], 10323):
            records.append({'status': 'PASS', 'index': index,
                            'j': groups.get(row['A'], 0), 'kind': 2,
                            'k': row['k'], 'A': row['A'], 'p': row['period'],
                            't': row['window_start'], 'bridge': row['bridge']})
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            shutil.copytree(ROOT / 'data', root / 'data')
            replay = root / 'replay.jsonl'
            replay.write_text(''.join(json.dumps(row) + '\n' for row in records), encoding='utf-8')
            self.assertEqual(audit(root, replay)['certificates'], 10331)
            path = root / 'data/certificates/collapse_checks.json'
            original = path.read_bytes()
            path.unlink()
            with self.assertRaisesRegex(RuntimeError, 'Missing required collapse evidence'):
                audit(root, replay)
            path.write_bytes(original)
            wrong = json.loads(original)
            wrong['records'][0]['A'] = 999
            path.write_text(json.dumps(wrong), encoding='utf-8')
            with self.assertRaisesRegex(RuntimeError, 'wrong or duplicate parameters'):
                audit(root, replay)
            path.write_bytes(original)
            for field in ('index', 'kind'):
                changed = [dict(row) for row in records]
                changed[0][field] = False
                replay.write_text(''.join(json.dumps(row) + '\n' for row in changed),
                                  encoding='utf-8')
                with self.subTest(boolean_field=field):
                    with self.assertRaisesRegex(RuntimeError, 'Invalid replay record'):
                        audit(root, replay)

    def test_package_rejects_corrupted_csv_certificate(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            for directory in ('src', 'methodology', 'paper', 'overleaf'):
                shutil.copytree(ROOT / directory, root / directory,
                                ignore=shutil.ignore_patterns('__pycache__'))
            shutil.copytree(ROOT / 'data', root / 'data')
            certificate = root / 'data/certificates/theorem_C_certificates.csv'
            original = certificate.read_bytes()
            self.assertIn(b',140,140,', original)
            certificate.write_bytes(original.replace(b',140,140,', b',141,140,', 1))
            env = os.environ.copy()
            env['PYTHONDONTWRITEBYTECODE'] = '1'
            result = subprocess.run(
                [sys.executable, 'src/verify_package.py'], cwd=root, env=env,
                capture_output=True, text=True, timeout=90)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('nonreproducible certificate', result.stderr)
            self.assertNotIn('PASS: solver self-tests', result.stdout)


if __name__ == '__main__':
    unittest.main()
