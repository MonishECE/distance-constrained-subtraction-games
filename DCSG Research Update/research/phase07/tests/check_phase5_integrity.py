#!/usr/bin/env python3
"""Check that resume logs and source edits reject corrupt input.

This tests the verification tools, not the mathematical conjecture.
"""
from __future__ import annotations

if not __debug__:
    raise RuntimeError('Verification requires assertions: run without -O/-OO or PYTHONOPTIMIZE')


import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from apply_safe_text_edits import edited
from replay_full_hierarchy import read_checkpoint


def main():
    samples = {
        'README.md': '# Test\n## Results\n',
        'paper/main.tex': ('Prior work on repetition-free subtraction games provides an adjacent '
                            'literature thread rather than a borrowed solution of the present '
                            '$m=1$ game \\cite{gurvich2012}.'),
        'paper/theorems/theorem_C.tex': ('The background on subtraction games and '
                            'no-repetition variants motivates the question '
                            '\\cite{winningways2001,gurvich2012}.'),
        'notes/current_findings.tex': ('the repetition-free variant in \\cite{gurvich2012} '
                            'is an adjacent literature thread, not the source of '
                            'the present formulas.'),
        'src/fast_solver.py': ('Total work is O(n_max) plus O(k) per full row,\n'
                               'and full rows occur with density O(1/k), '
                               'so the whole solve is O(n_max).'),
        'paper/README.md': ('Compile twice with pdfLaTeX to resolve references. '
                             'Single-file equivalents are in `../overleaf/`. '
                             'The LaTeX sources are authoritative; '
                             'compile them to produce PDFs.\n\n') * 2,
    }
    for path, original in samples.items():
        changed, result = edited(path,original)
        assert result == 'change' and changed != original, path
        repeated, result = edited(path,changed)
        assert result == 'already-applied' and repeated == changed, path
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / 'replay.jsonl'
        record = dict(A=86,k=58,p=204,t=58,bridge=319,status='PASS')
        key = {(86,58)}
        p.write_text(json.dumps(record)+'\n')
        done, errors = read_checkpoint(p,key)
        assert len(done)==1 and not errors
        bad = dict(record,bridge=999)
        p.write_text(json.dumps(bad)+'\n')
        done, errors = read_checkpoint(p,key)
        assert errors and not done
        bad = dict(record,k=57)
        p.write_text(json.dumps(bad)+'\n')
        done, errors = read_checkpoint(p,key)
        assert errors and not done
        bad = dict(record,status='FAIL')
        p.write_text(json.dumps(bad)+'\n')
        done, errors = read_checkpoint(p,key)
        assert errors and not done
        p.write_text(json.dumps(record)+'\n'+json.dumps(dict(record,t=0,bridge=261))+'\n')
        done, errors = read_checkpoint(p,key)
        assert errors
    print('PASS: 6 source-edit rules, idempotence, 4 checkpoint corruption tests')

if __name__=='__main__': main()
