"""Compact inventory of existing translation work, without binary metadata."""
from collections import Counter
import json
from workbench import ROOT, read, write

report=[]
for cat in ('game_text','story_text'):
    for p in sorted((ROOT/'translations'/cat).glob('*.json')):
        b=read(p)
        rows=[r for r in b['records'] if r['status']=='pending']
        nonempty=[r for r in b['records'] if r['source']]
        report.append({'category':cat,'bank':b['bank'],'count':len(b['records']),
            'pending':len(rows),'unique_pending':len(set(r['source'] for r in rows)),
            'characters':sum(len(r['source']) for r in rows),
            'samples':[r['source'][:140] for r in (nonempty[:2]+nonempty[len(nonempty)//2:len(nonempty)//2+1])]})
write(ROOT/'reports/translation_inventory.json',report)
for r in report:
    if r['category']=='game_text':
        print(json.dumps(r,ensure_ascii=True))
