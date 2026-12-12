"""User instruction: Pokemon species and nicknames keep their original names."""
from functools import lru_cache
import json
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]
POLICY='preserve-original-pokemon-names-v1'

@lru_cache(maxsize=1)
def species_names():
    bank=json.loads((ROOT/'translations/game_text/0055_00.json').read_text(encoding='utf-8'))
    return tuple(r['source'] for r in bank['records'][1:])

@lru_cache(maxsize=1)
def patterns():
    return {name:re.compile(r'(?<!\w)'+re.escape(name)+r'(?!\w)') for name in (*species_names(),'Nebby')}

@lru_cache(maxsize=1)
def combined_pattern():
    return re.compile(r'(?<!\w)(?:'+'|'.join(re.escape(n) for n in sorted(patterns(),key=len,reverse=True))+r')(?!\w)')

def missing_names(source,target):
    # Canonical literal line controls are not letters belonging to names.
    source=re.sub(r'\\[nrc]',' ',source)
    target=re.sub(r'\\[nrc]',' ',target)
    mentioned={m.group(0) for m in combined_pattern().finditer(source)}
    return sorted(name for name in mentioned if not patterns()[name].search(target))

def ensure_names(source,target,category,bank,ident):
    if category=='game_text' and bank==55 and ident!=0:
        if source!=target:raise ValueError(f'Pokemon species name changed: {source} -> {target}')
    if category=='game_text' and bank==114 and combined_pattern().search(source):
        if source!=target:raise ValueError(f'Pokemon form name changed: {source} -> {target}')
    missing=missing_names(source,target)
    if missing:raise ValueError(f'Original Pokemon name missing at {category}/{bank}/{ident}: {missing}')
