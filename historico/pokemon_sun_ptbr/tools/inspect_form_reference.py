"""Compact GO form-name evidence from the already retained language files."""
import sys
from workbench import ROOT,read,bank_path
sys.stdout.reconfigure(encoding='utf-8')
data=read(ROOT/'references/pogo_names/en.json')['data'];en=dict(zip(data[::2],data[1::2]))
data=read(ROOT/'references/pogo_names/pt.json')['data'];pt=dict(zip(data[::2],data[1::2]))
query=sys.argv[1].lower()
if query=='--sun':
    sources={r['source'] for r in read(bank_path('game_text',114))['records'] if r['status']=='pending'}
    matches=[(k,v,pt.get(k)) for k,v in en.items() if k.startswith('form_') and v in sources]
else:
    matches=[(k,v,pt.get(k)) for k,v in en.items() if query in k.lower() and len(v)<90]
for k,envalue,ptvalue in matches[:220]:print(k,'|',envalue,'|',ptvalue)
print('total',len(matches))
