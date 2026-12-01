#!/usr/bin/env python3
"""Prepare or apply exact small source corrections on a NON-MAIN Git branch.

Default: read only. Use --apply only after creating a separate working branch.
No theorem statement, certificate, code algorithm, or history is removed.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import subprocess


def replace_exact(text: str, before: str, after: str, name: str):
    if before in text:
        if text.count(before) != 1:
            raise ValueError(f'{name}: old text has multiple matches')
        return text.replace(before, after, 1), 'change'
    if after in text:
        return text, 'already-applied'
    raise ValueError(f'{name}: source text changed; review manually')


def edited(path: str, txt: str):
    if path == 'README.md':
        added = ('**Prior research:** Gurvich (2012) studied the distance rule '
                 'and reported numerical `m=1` patterns. Some `P_k` examples '
                 'match our `k=58,59` early outcomes. Check the parameter '
                 "convention: the report's main rule allows removals through "
                 '`k-1`, while the later `P_k` examples agree with a maximum '
                 'removal `k` in the checked prefixes. Neither the rule nor '
                 'those early observations is new.\n\n')
        if added.rstrip() in txt:
            return txt, 'already-applied'
        if txt.count('## Results') != 1:
            raise ValueError('README.md: Results heading missing or repeated')
        eol = '\r\n' if '\r\n' in txt else '\n'
        return txt.replace('## Results', added.replace('\n', eol) + '## Results', 1), 'change'
    if path == 'paper/main.tex':
        old = ('Prior work on repetition-free subtraction games provides an adjacent '
               'literature thread rather than a borrowed solution of the present '
               '$m=1$ game \\cite{gurvich2012}.')
        new = ('Gurvich~\\cite{gurvich2012} studied the previous-move distance '
               'rule and printed $m=1$ examples. The original main rule uses '
               'removals through $k-1$; the later numerical labels agree with '
               'a maximum removal $k$ over checked prefixes. We compare only '
               'after normalizing the move limit. The fixed-parameter '
               'certificates need a separate originality review.')
        return replace_exact(txt, old, new, path)
    if path == 'paper/theorems/theorem_C.tex':
        old = ('The background on subtraction games and no-repetition variants '
               'motivates the question \\cite{winningways2001,gurvich2012}.')
        new = ('Standard subtraction games provide background '
               '\\cite{winningways2001}. Gurvich~\\cite{gurvich2012} '
               'studied the distance rule and reported numerical $m=1$ '
               'examples. The original main-game move limit is $k-1$, '
               'while the later $P_k$ data agree with a maximum removal $k$ '
               'in checked prefixes. These conventions need a clear '
               'comparison before any novelty claim.')
        return replace_exact(txt, old, new, path)
    if path == 'notes/current_findings.tex':
        old = ('the repetition-free variant in \\cite{gurvich2012} is an '
               'adjacent literature thread, not the source of the present formulas.')
        new = ('Gurvich~\\cite{gurvich2012} introduced the distance rule and '
               'gave numerical $m=1$ examples. Claims of originality for '
               'the present proofs and parameter families require a careful '
               'comparison with that report.')
        return replace_exact(txt, old, new, path)
    if path == 'src/fast_solver.py':
        old = ('Total work is O(n_max) plus O(k) per full row,\n'
               'and full rows occur with density O(1/k), so the whole solve is O(n_max).')
        new = ('Each registered event is processed once. There are at most '\
               'O(n_max*k) events, giving a safe O(n_max*k) worst-case time bound '\
               'and O(n_max) stored arrays, excluding returned row codes.')
        return replace_exact(txt, old, new, path)
    if path == 'paper/README.md':
        sentence = ('Compile twice with pdfLaTeX to resolve references. Single-file '
                    'equivalents are in `../overleaf/`. The LaTeX sources are '
                    'authoritative; compile them to produce PDFs.')
        if txt.count(sentence) == 1:
            return txt, 'already-applied'
        if txt.count(sentence) != 2:
            raise ValueError('paper/README.md: repeated sentence changed')
        pos = txt.rfind(sentence)
        # Remove the second copy and the blank line before it.
        return txt[:pos].rstrip('\r\n') + txt[pos+len(sentence):], 'change'
    raise ValueError('Unsupported path: ' + path)


PATHS = ['README.md', 'paper/main.tex', 'paper/theorems/theorem_C.tex',
         'notes/current_findings.tex', 'src/fast_solver.py', 'paper/README.md']


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--root',type=Path,default=Path.cwd())
    parser.add_argument('--apply',action='store_true',help='Write changes on a separate branch')
    args=parser.parse_args()
    root=args.root.resolve()
    if args.apply:
        p=subprocess.run(['git','branch','--show-current'],cwd=root,
                         capture_output=True,text=True)
        branch=p.stdout.strip()
        if p.returncode != 0 or branch in ('', 'main','master'):
            raise SystemExit('REFUSE WRITE: a named, non-main Git branch is required')
    # Check ALL source files before the first write. Do not partially apply if one
    # file has changed since this patch was prepared.
    proposed = []
    for relative in PATHS:
        target = root / relative
        if not target.is_file():
            raise SystemExit(f'Missing original source: {target}')
        before = target.read_bytes()
        original = before.decode('utf-8')
        revised, status = edited(relative, original)
        proposed.append((relative, target, revised, status))
    count = sum(status == 'change' for _, _, _, status in proposed)
    if args.apply:
        # Keep unrelated user work. A changed tracked file requires a manual review.
        dirty = subprocess.run(['git', 'diff', '--name-only', 'HEAD', '--', *PATHS],
                               cwd=root, capture_output=True, text=True, check=True)
        if dirty.stdout.strip():
            raise SystemExit('REFUSE WRITE: tracked source has uncommitted edits:\n' + dirty.stdout)
        for relative, target, revised, status in proposed:
            if status == 'change':
                target.write_bytes(revised.encode('utf-8'))
    for relative, target, revised, status in proposed:
        print(f'{status.upper():15s} {relative}')
    print(('APPLIED' if args.apply else 'CHECKED'),f'{count} proposed changes')
    if not args.apply:
        print('Read-only preview. Create a separate branch and add --apply to write.')

if __name__=='__main__':
    main()
