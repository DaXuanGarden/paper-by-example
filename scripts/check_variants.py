#!/usr/bin/env python3
"""Optional offline check of author-provided JSON. Does not score writing quality."""
import argparse
import json
import re
from pathlib import Path
from difflib import SequenceMatcher
from itertools import combinations

if __package__:
    from .literal import contains, normal, sentences
else:
    from literal import contains, normal, sentences


def check_groups(groups, text, key):
    """Check optional groups of literal phrases. Co-occurrence is not proof."""
    if not isinstance(groups, dict):
        return [f'{key} expected same_sentence object']
    spans = list(sentences(text)) if groups else []
    errors = []
    for label, parts in groups.items():
        if (not isinstance(label, str) or not label.strip() or not isinstance(parts, list)
                or not all(isinstance(p, str) and p.strip() for p in parts)
                or len({normal(p) for p in parts}) < 2):
            errors.append(f'{key} expected two distinct phrases for same_sentence: {label}')
        elif not any(all(contains(span, p) for p in parts) for span in spans):
            errors.append(f'{key} check same sentence: {label}')
    return errors


def check_transfer(data, draft, text):
    """Check optional source excerpts and required associations, not semantics."""
    key = draft['id']
    errors = check_groups(data.get('same_sentence', {}), text, key)
    for label, alternatives in data.get('anchors', {}).items():
        if not isinstance(alternatives, list) or not any(contains(text, a) for a in alternatives):
            errors.append(f'{key} check fact: {label}')
    if 'models' not in data and 'uses' not in draft:
        return errors
    models = data.get('models', {})
    cited = set(draft['sources']) - {'original'}
    found = set()
    uses = draft.get('uses', [])
    if not isinstance(uses, list) or not isinstance(models, dict):
        return errors + [f'{key} expected uses list and models object']
    for item in uses:
        if not isinstance(item, dict) or not all(isinstance(item.get(k), str) and item[k].strip()
                                                for k in ('id', 'quote', 'target', 'move')):
            errors.append(f'{key} incomplete transfer')
            continue
        sid = item['id']
        found.add(sid)
        if sid not in cited or not contains(models.get(sid), item['quote']):
            errors.append(f'{key} check source excerpt {sid}')
        if not contains(text, item['target']):
            errors.append(f'{key} check draft excerpt {sid}')
    if cited - found:
        errors.append(f'{key} missing transfer: {sorted(cited - found)}')
    return errors


def check(data):
    issues, review, seen = [], [], []
    versions = data['versions']
    if not isinstance(versions, list) or not versions or len(versions) != data['count']:
        issues.append('Wrong number of drafts')
    if not isinstance(versions, list):
        return {'errors': issues, 'review': review, 'versions': 0}
    for n, v in enumerate(versions, 1):
        if not isinstance(v, dict) or not all(isinstance(v.get(k), str) for k in ('id', 'text', 'focus', 'note')):
            issues.append(f'Incomplete draft at position {n}')
            continue
        key = v['id']
        if key != f'V{n:02d}':
            issues.append(f'Unexpected draft ID at position {n}')
        text = v['text'].strip()
        if not text or not v['focus'].strip() or not v['note'].strip():
            issues.append(f'{key} missing text, focus or note')
        if not isinstance(v.get('sources'), list) or not v['sources'] or any(s not in list(data['source_ids']) + ['original'] for s in v['sources']):
            issues.append(f'{key} missing or unknown source')
        else:
            issues.extend(check_transfer(data, v, text))
        if not text.startswith(data.get('opening', '')):
            issues.append(f'{key} changed opening')
        for s in data.get('required', []):
            if s not in text:
                issues.append(f'{key} missing {s}')
        for s in data.get('forbidden', []):
            if s.casefold() in text.casefold():
                issues.append(f'{key} check {s}')
        words = re.findall(r'\w+', text.removeprefix(data.get('opening', '')).casefold())
        seen.append((key, v['focus'].strip(), words))
    for (a, f, u), (b, g, v) in combinations(seen, 2):
        if f == g or u == v:
            issues.append(f'{a} and {b} repeat a focus or draft')
        elif SequenceMatcher(None, u, v, autojunk=False).ratio() >= 0.78:
            review.append(f'{a} and {b} share wording. Compare the main claims manually.')
    return {'errors': issues, 'review': review, 'versions': len(versions)}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('json_file', type=Path)
    try:
        result = check(json.loads(parser.parse_args().json_file.read_text(encoding='utf-8-sig')))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(bool(result['errors']))
