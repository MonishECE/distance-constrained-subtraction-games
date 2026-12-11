#!/usr/bin/env python3
"""Check preserved evidence using canonical JSON hashes and exact CSV/JSONL bytes."""
import argparse
import hashlib
import json
from pathlib import Path
import re

DATA_DIRECTORIES = ('data', 'results/affine')
MANIFEST = Path('data/SHA256SUMS.txt')


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'Duplicate JSON key: {key}')
        result[key] = value
    return result


def loads_json_strict(text):
    def reject_constant(value):
        raise ValueError(f'Non-standard JSON numeric value: {value}')
    return json.loads(text, object_pairs_hook=unique_object, parse_constant=reject_constant)


def load_json_strict(path):
    return loads_json_strict(path.read_text(encoding='utf-8'))


def evidence_files(root):
    files = []
    for directory in DATA_DIRECTORIES:
        base = root / directory
        if base.exists():
            files.extend(path for path in base.rglob('*') if path.is_file()
                         and path != root / MANIFEST
                         and path.name != 'regime_hierarchy_j13_records.jsonl')
    return sorted(files, key=lambda path: path.relative_to(root).as_posix())


def digest(path):
    if path.suffix == '.json':
        value = load_json_strict(path)
        data = json.dumps(value, sort_keys=True, separators=(',', ':'),
                          ensure_ascii=False).encode('utf-8')
    else:
        data = path.read_bytes()
    return hashlib.sha256(data).hexdigest()


def write_manifest(root):
    lines = [f'{digest(path)}  {path.relative_to(root).as_posix()}\n'
             for path in evidence_files(root)]
    destination = root / MANIFEST
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(''.join(lines).encode('ascii'))
    return len(lines)


def check_manifest(root):
    path = root / MANIFEST
    if not path.is_file():
        raise RuntimeError(f'Missing evidence manifest: {path}')
    recorded = {}
    for line_number, line in enumerate(path.read_text(encoding='ascii').splitlines(), 1):
        match = re.fullmatch(r'([0-9a-f]{64})  ([^\r\n]+)', line)
        if not match:
            raise RuntimeError(f'Malformed manifest line {line_number}')
        checksum, name = match.groups()
        relative = Path(name)
        if relative.is_absolute() or '..' in relative.parts or name in recorded:
            raise RuntimeError(f'Unsafe or duplicate manifest path at line {line_number}')
        recorded[name] = checksum
    actual = {path.relative_to(root).as_posix(): digest(path)
              for path in evidence_files(root)}
    if recorded != actual:
        missing = sorted(set(recorded) - set(actual))
        unexpected = sorted(set(actual) - set(recorded))
        changed = sorted(name for name in set(actual) & set(recorded)
                         if actual[name] != recorded[name])
        raise RuntimeError(f'Evidence hash mismatch: missing={missing}, '
                           f'unexpected={unexpected}, changed={changed}')
    return len(actual)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='check without changing the manifest')
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    root = args.root.resolve()
    if args.check:
        count = check_manifest(root)
        print(f'PASS: {count} preserved evidence files match {MANIFEST}')
    else:
        count = write_manifest(root)
        print(f'Wrote {MANIFEST} with {count} evidence hashes; review the diff before committing')


if __name__ == '__main__':
    main()
