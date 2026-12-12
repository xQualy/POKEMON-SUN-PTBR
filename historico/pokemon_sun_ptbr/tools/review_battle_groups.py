"""Read-only review view of identical messages with explicit actor roles.

Only line wrapping and the inspected wild/opposing/Totem actor inflections
are compacted. Every included record ID remains visible. Layout is not approved.
"""
import re
import sys
from workbench import read, bank_path
from battle_scope_view import P, canonical

sys.stdout.reconfigure(encoding='utf-8')
CONTRACTIONS = {'do': 'de', 'ao': 'a', 'no': 'em', 'pelo': 'por', 'o': ''}


def target_view(row):
    target = re.sub(' +', ' ', row['target'].replace(r'\n', ' '))
    bindings = {}
    for match in P.finditer(row['source'].replace(r'\n', ' ')):
        token, role = match['token'], match['role'] or ''
        suffix = ('selvagem' if 'wild' in role else 'adversário'
                  if 'opposing' in role else 'Totem' if role else '')
        assert token not in bindings or bindings[token] == suffix, row['id']
        bindings[token] = suffix
    for token, suffix in bindings.items():
        if not suffix:
            continue
        actor = token + ' ' + suffix
        assert actor in target, ('actor role missing', row['id'], actor, target)
        pattern = r'\b(do|ao|no|pelo|o|Do|Ao|No|Pelo|O) ' + re.escape(actor)
        def contract(match):
            prep = CONTRACTIONS[match[1].lower()]
            if prep and match[1][0].isupper():
                prep = prep.capitalize()
            return (prep + ' ' if prep else '') + token
        target = re.sub(pattern, contract, target)
        target = target.replace(actor, token)
    return canonical(target)


if __name__ == '__main__':
    bank, first, last = map(int, sys.argv[1:4])
    groups = {}
    for row in read(bank_path('game_text', bank))['records']:
        if not first <= row['id'] <= last or row['status'] not in ('translated', 'reviewed'):
            continue
        key = (canonical(row['source']), target_view(row))
        groups.setdefault(key, []).append(row['id'])
    for (source, target), ids in groups.items():
        print(','.join(map(str, ids)) + ' | ' + source + ' -> ' + target)
