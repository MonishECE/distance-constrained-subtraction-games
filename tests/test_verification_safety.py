"""Regression checks for verification modes that could otherwise report false PASS."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
VERIFIERS = (
    'src/regime_hierarchy.py',
    'src/verify_package.py',
    'src/verify_hierarchy.py',
    'src/verify_j13.py',
    'src/check_j13_evidence.py',
    'src/verify_theorem_A.py',
    'src/large_scale_checks.py',
    'src/targeted_scans.py',
    'methodology/theorem_B/verify_theorems_ab.py',
    'methodology/theorem_C/verify_theorem_c.py',
)
VERIFIERS += tuple(
    str(path.relative_to(ROOT))
    for path in (ROOT / 'DCSG Research Update').rglob('*.py')
    if 'assert' in path.read_text(encoding='utf-8'))


class VerificationSafetyTests(unittest.TestCase):
    def test_optimized_scripts_and_imports_reject_before_writing(self):
        for mode in ('-O', '-OO', 'environment'):
            for script in VERIFIERS:
                for imported in (False, True):
                    with self.subTest(mode=mode, script=script, imported=imported):
                        env = os.environ.copy()
                        env.pop('PYTHONOPTIMIZE', None)
                        env['PYTHONDONTWRITEBYTECODE'] = '1'
                        flags = [] if mode == 'environment' else [mode]
                        if mode == 'environment':
                            env['PYTHONOPTIMIZE'] = '1'
                        path = ROOT / script
                        args = (['-c', 'import runpy, sys; runpy.run_path(sys.argv[1])', str(path)]
                                if imported else [str(path)])
                        with tempfile.TemporaryDirectory() as td:
                            result = subprocess.run(
                                [sys.executable, *flags, *args], cwd=td, env=env,
                                capture_output=True, text=True, timeout=30)
                            self.assertNotEqual(result.returncode, 0)
                            self.assertIn('Verification requires assertions', result.stderr)
                            self.assertNotIn('PASS', result.stdout)
                            self.assertEqual(list(Path(td).iterdir()), [])

    def test_theorem_a_rejects_an_insufficient_period_search(self):
        with tempfile.TemporaryDirectory() as td:
            output = Path(td) / 'certificate.json'
            result = subprocess.run(
                [sys.executable, str(ROOT / 'src/verify_theorem_A.py'),
                 '--k-max', '1', '--m-max', '0', '--upto', '0', '--out', str(output)],
                cwd=ROOT, capture_output=True, text=True, timeout=30)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('No repeated 1-row window', result.stderr)
            self.assertNotIn('PASS:', result.stdout)
            self.assertFalse(output.exists())

    def test_sync_check_detects_drift_even_when_optimized(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            for directory in ('paper', 'overleaf', 'methodology'):
                shutil.copytree(ROOT / directory, root / directory)
            (root / 'src').mkdir()
            shutil.copy2(ROOT / 'src/sync_manuscripts.py', root / 'src')
            command = [sys.executable, '-O', 'src/sync_manuscripts.py', '--check']
            clean = subprocess.run(command, cwd=root, capture_output=True, text=True, timeout=30)
            self.assertEqual(clean.returncode, 0, clean.stderr)
            for name in ('main.tex', 'theorem_A.tex', 'theorem_B.tex', 'theorem_C.tex'):
                with self.subTest(manuscript=name):
                    path = root / 'overleaf' / name
                    original = path.read_bytes()
                    with path.open('a', encoding='utf-8') as f:
                        f.write('\n% deliberate drift\n')
                    drift = subprocess.run(command, cwd=root, capture_output=True, text=True, timeout=30)
                    self.assertNotEqual(drift.returncode, 0)
                    self.assertIn(f'Manuscript out of sync: overleaf/{name}', drift.stderr)
                    path.write_bytes(original)


if __name__ == '__main__':
    unittest.main()
