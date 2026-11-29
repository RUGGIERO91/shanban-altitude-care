#!/usr/bin/env python3
"""Check package structure and references; does not assess medical advice."""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote


def check(root):
    root = root.resolve()
    errors = []
    links = 0
    for filename in ('SKILL.md', 'LICENSE', 'THIRD_PARTY_NOTICES.md', 'agents/openai.yaml'):
        if not (root / filename).is_file():
            errors.append(f'Missing: {filename}')
    entry = root / 'SKILL.md'
    if entry.is_file():
        body = entry.read_text(encoding='utf-8-sig')
        front = re.match(r'^---\n(.*?)\n---', body, re.S)
        if not front:
            errors.append('Missing frontmatter')
        else:
            for field in ('name', 'description'):
                if not re.search(r'^' + field + r':\s*\S', front[1], re.M):
                    errors.append(f'Missing frontmatter field: {field}')
    for path in sorted(root.rglob('*.md')):
        for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)', path.read_text(encoding='utf-8-sig')):
            if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', target):
                continue
            filename, _, anchor = target.partition('#')
            destination = (path.parent / unquote(filename)).resolve() if filename else path
            links += 1
            if not destination.is_relative_to(root) or not destination.is_file():
                errors.append(f'{path.relative_to(root)}: invalid local target {target}')
            elif re.fullmatch(r'e\d+', anchor or ''):
                if f'id="{anchor}"' not in destination.read_text(encoding='utf-8-sig'):
                    errors.append(f'{path.relative_to(root)}: missing evidence anchor {target}')
    for path in sorted((root / 'scripts').glob('*.py')):
        try:
            ast.parse(path.read_text(encoding='utf-8-sig'), filename=str(path))
        except SyntaxError as error:
            errors.append(f'{path.name}: {error}')
    provenance = root / 'references/provenance.json'
    if provenance.is_file():
        try:
            record = json.loads(provenance.read_text(encoding='utf-8'))
            expected = record.get('upstream', {}).get('license_sha256')
            license_file = root / 'third_party/WellAlly-health.LICENSE'
            if expected and (not license_file.is_file() or hashlib.sha256(license_file.read_bytes()).hexdigest() != expected):
                errors.append('Upstream MIT license differs from recorded hash')
        except (ValueError, OSError) as error:
            errors.append(f'Cannot read provenance: {error}')
    return {'ok': not errors, 'local_links_checked': links, 'errors': errors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    result = check(args.root)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result['ok'] else 1


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    raise SystemExit(main())
