"""Bounded item-name comparison with retained GO localization evidence."""
from workbench import ROOT,read,bank_path
import sys
sys.stdout.reconfigure(encoding='utf-8')
en=read(ROOT/'references/pogo_names/en.json')['data']; pt=read(ROOT/'references/pogo_names/pt.json')['data']
en=dict(zip(en[::2],en[1::2]));pt=dict(zip(pt[::2],pt[1::2]))
for r in read(bank_path('game_text',36))['records']:
    pairs=[(k,pt[k]) for k,v in en.items() if v==r['source'] and k in pt and ('name' in k or 'item' in k)]
    if pairs:print(r['id'],r['source'],pairs)
print('BRANCH EXAMPLES')
for i in (0,50,51,53,95,113,149,213,216,240,260,328,428,466,505,628,656,776,904):
    print(i,*[read(bank_path('game_text',b))['records'][i]['source'] for b in (36,37,38)],sep=' | ')
