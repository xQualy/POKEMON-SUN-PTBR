from workbench import read, ROOT, bank_path, write
from collections import defaultdict

directory=ROOT/'references/pogo_names'
def names(path):
    d=read(path)['data']
    return dict(zip(d[::2],d[1::2]))
en,pt=names(directory/'en.json'),names(directory/'pt.json')
index=defaultdict(list)
for key,value in en.items():
    if key.startswith('move_name_') and key in pt:
        index[value].append((key,pt[key]))
bank=read(bank_path('game_text',113))
matches,missing=[],[]
for r in bank['records']:
    candidates=index.get(r['source'],[])
    if candidates:
        assert len(set(v for k,v in candidates))==1,(r,candidates)
        row={'id':r['id'],'en':r['source'],'pt':candidates[0][1],'resource_ids':[k for k,v in candidates]}
        matches.append(row)
        print(f"{r['id']} | {r['source']} | {candidates[0][1]}")
    else: missing.append({'id':r['id'],'en':r['source']})
write(directory/'move_matches.json',matches)
write(directory/'move_missing.json',missing)
print('MATCHES',len(matches),'MISSING',len(missing))
