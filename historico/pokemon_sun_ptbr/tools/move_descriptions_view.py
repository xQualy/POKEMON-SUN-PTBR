"""Read-only source view for descriptions; exact duplicates list all move IDs."""
import sys
from workbench import read,bank_path
sys.stdout.reconfigure(encoding='utf-8')
rows=read(bank_path('game_text',112))['records']
names=read(bank_path('game_text',113))['records']
groups={}
for r in rows:
    if r['status']=='pending':groups.setdefault(r['source'],[]).append(r['id'])
first=int(sys.argv[1]);last=int(sys.argv[2])
for source,ids in groups.items():
    if first<=ids[0]<=last:
        print(','.join(map(str,ids))+' '+names[ids[0]]['source']+' | '+source)
