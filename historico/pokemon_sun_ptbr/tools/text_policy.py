"""User-requested text character restriction, separate from source transcription.

No Latin tilde/cedilla; other accented Latin letters must already exist in the
English source corpus. Source, control parameters and private glyph tags remain
immutable. This is an explicit user preference, not a claim about engine support.
"""
from collections import Counter
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import unicodedata

ROOT=Path(__file__).resolve().parents[1]
POLICY='english-source-accents-no-tilde-no-cedilla-v1'


def latin_accent(ch):
    d=unicodedata.normalize('NFD',ch)
    return len(d)>1 and 'LATIN' in unicodedata.name(d[0],'') and any(unicodedata.combining(c) for c in d[1:])


@lru_cache(maxsize=1)
def source_accents():
    counts=Counter()
    for category in ('game_text','story_text'):
        data=json.loads((ROOT.parent/'pokemon_sun_textos/decoded'/f'{category}.json').read_text(encoding='utf-8'))
        for m in data['members']:
            for r in m['text_file']['records']:
                counts.update(ch for ch in r['text'] if latin_accent(ch))
    return counts


def normalize_text(text):
    allowed=source_accents()
    result=[]
    for ch in text:
        d=unicodedata.normalize('NFD',ch)
        if latin_accent(ch) and (ch not in allowed or '\u0303' in d or '\u0327' in d):
            result.append(''.join(c for c in d if not unicodedata.combining(c)))
        elif unicodedata.combining(ch):
            # Drafts use precomposed characters; standalone combining marks
            # cannot be introduced as a workaround for a forbidden accent.
            continue
        else:
            result.append(ch)
    return ''.join(result)


def violations(text):
    return sorted({ch for ch in text if normalize_text(ch)!=ch})


def apply_existing():
    changed=[]
    for p in sorted((ROOT/'translations').rglob('*.json')):
        b=json.loads(p.read_text(encoding='utf-8'))
        dirty=False
        for r in b['records']:
            if r['target'] is None: continue
            before=r['target']
            after=normalize_text(before)
            if after!=before:
                r['target']=after
                r['text_policy']=POLICY
                r['text_policy_prior_sha256']=hashlib.sha256(before.encode('utf-8')).hexdigest()
                changed.append(f'{b["category"]}/{b["bank"]}/{b["subindex"]}/{r["id"]}')
                dirty=True
        if dirty:
            tmp=p.with_suffix('.json.tmp')
            tmp.write_text(json.dumps(b,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
            tmp.replace(p)
    report={'policy':POLICY,'user_requested':True,
            'always_removed':['LATIN COMBINING TILDE','LATIN COMBINING CEDILLA'],
            'source_accents':dict(sorted(source_accents().items())),
            'allowed_accents':[c for c in sorted(source_accents()) if normalize_text(c)==c],
            'changed_targets':len(changed),'changed_ids':changed,
            'source_files_modified':False,'technical_marker_tilde_preserved':True}
    dest=ROOT/'reports/character_policy.json'
    dest.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k!='changed_ids'},ensure_ascii=True))


if __name__=='__main__': apply_existing()
