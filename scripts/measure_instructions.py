#!/usr/bin/env python3
"""Count core instruction characters, excluding examples, evidence and licenses."""
import argparse
import json
from pathlib import Path
import sys

FILES = (
    'SKILL.md',
    'references/architecture.md',
    'references/eight-module-workflow.md',
    'references/evidence-and-safety.md',
    'references/infographic-workflow.md',
)


def measure(root):
    counts = {name: len((root / name).read_text(encoding='utf-8')) for name in FILES if (root / name).is_file()}
    return {'characters': counts, 'total': sum(counts.values()), 'unit': 'Unicode characters including Markdown and frontmatter; not model tokens'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--baseline', type=Path, help='Optional earlier skill directory')
    args = parser.parse_args()
    if not (args.root / 'SKILL.md').is_file():
        parser.error('--root must contain SKILL.md')
    result = {'current': measure(args.root)}
    if args.baseline:
        if not (args.baseline / 'SKILL.md').is_file():
            parser.error('--baseline must contain SKILL.md')
        result['baseline'] = measure(args.baseline)
        result['change_characters'] = result['current']['total'] - result['baseline']['total']
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    main()
