"""Persistent, per-bank translation workbench. Never marks pending text complete."""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
from text_policy import normalize_text, POLICY
from pokemon_name_policy import ensure_names

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT.parent / 'pokemon_sun_textos'
VALID = {'pending', 'translated', 'reviewed', 'preserved', 'blocked'}


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def write(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + '.tmp')
    temp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    temp.replace(path)


def bank_path(category, bank, sub=0):
    return ROOT / 'translations' / category / f'{bank:04d}_{sub:02d}.json'


def initialize():
    for category in ('game_text', 'story_text'):
        archive = read(SOURCE / 'decoded' / f'{category}.json')
        for m in archive['members']:
            dest = bank_path(category, m['index'], m['subindex'])
            if dest.exists():
                continue
            rows = []
            for r in m['text_file']['records']:
                text = r['text']
                reason = 'Entrada originalmente vazia.' if not text else (
                    'Marcador técnico original de texto não preenchido.'
                    if re.fullmatch(r'\[~ \d+\]', text) else None)
                rows.append({'id': r['id'], 'source': text,
                             'target': text if reason else None,
                             'status': 'preserved' if reason else 'pending',
                             'reason': reason or 'Tradução e revisão linguística pendentes.',
                             'reviewed_by': None})
            write(dest, {'category': category, 'bank': m['index'], 'subindex': m['subindex'],
                         'source_sha256': m['text_file']['metadata']['sha256'], 'records': rows})
    return progress()


def progress():
    counts, bycat = Counter(), {}
    all_records = 0
    pending_chars = 0
    banks = []
    for category in ('game_text', 'story_text'):
        c = Counter()
        for p in sorted((ROOT / 'translations' / category).glob('*.json')):
            b = read(p)
            bc = Counter()
            for r in b['records']:
                assert r['status'] in VALID, (p, r['id'])
                assert r['status'] in ('pending', 'blocked') or isinstance(r['target'], str)
                assert r['status'] != 'preserved' or r['reason']
                assert r['status'] != 'reviewed' or r['reviewed_by']
                c[r['status']] += 1
                bc[r['status']] += 1
                pending_chars += len(r['source']) if r['status'] in ('pending', 'blocked') else 0
            banks.append({'category': category, 'bank': b['bank'], 'subindex': b['subindex'],
                          'counts': dict(bc)})
        bycat[category] = dict(c)
        counts.update(c)
        all_records += sum(c.values())
    result = {'total': all_records, 'counts': dict(counts), 'by_category': bycat,
              'pending_source_characters': pending_chars,
              'complete': all_records == 44042 and not any(counts[s] for s in ('pending', 'translated', 'blocked')),
              'banks': banks}
    write(ROOT / 'progress.json', result)
    print(json.dumps({k:v for k,v in result.items() if k != 'banks'}, ensure_ascii=True))
    return result


def show(category, first, last=None, pending_only=False):
    for i in range(first, (first if last is None else last) + 1):
        for p in sorted((ROOT / 'translations' / category).glob(f'{i:04d}_*.json')):
            b = read(p)
            print(f'BANK {category}/{b["bank"]}/{b["subindex"]}')
            for r in b['records']:
                if pending_only and r['status'] != 'pending':
                    continue
                print(json.dumps({'id':r['id'], 'source':r['source'],
                                  **({'target':r['target']} if r['target'] != None else {})}, ensure_ascii=True))


def apply(category, bank, updates, reviewer=None, sub=0):
    p = bank_path(category, bank, sub)
    b = read(p)
    seen = set()
    for u in updates:
        i = u['id']
        assert i not in seen
        seen.add(i)
        r = b['records'][i]
        assert r['id'] == i
        if 'source' in u:
            assert u['source'] == r['source'], f'Source mismatch {category}/{bank}/{i}'
        assert isinstance(u['target'], str)
        u = dict(u)
        u['target'] = normalize_text(u['target'])
        if r['status'] == 'reviewed' and not u.get('override_review'):
            # Rerunning an old draft must never overwrite later review.
            continue
        if r['status'] == 'preserved' and not u.get('override_preservation'):
            assert u['target'] == normalize_text(r['target']), f'Preserved entry changed {i}'
            continue
        status = u.get('status', 'translated')
        ensure_names(r['source'],u['target'],category,bank,i)
        assert status in VALID and status not in ('pending', 'blocked')
        if status == 'reviewed':
            assert reviewer or u.get('reviewed_by')
        r.update(target=u['target'], status=status,
                 reason=u.get('reason', 'Tradução realizada; revisão independente pendente.'),
                 reviewed_by=u.get('reviewed_by', reviewer))
        r['text_policy'] = POLICY
    write(p, b)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('command', choices=['init','progress','show','apply'])
    p.add_argument('args', nargs='*')
    p.add_argument('--pending-only', action='store_true')
    a = p.parse_args()
    if a.command == 'init': initialize()
    elif a.command == 'progress': progress()
    elif a.command == 'show': show(a.args[0], int(a.args[1]), int(a.args[2]) if len(a.args)>2 else None, a.pending_only)
    else:
        updates = read(a.args[2])
        apply(a.args[0], int(a.args[1]), updates)
        progress()
