from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
def series(n,s):
    rs=read(bank_path('game_text',n))['records']
    pairs={}
    for row in s.strip().splitlines():
        key,ts=row.split(' ',1)
        for i,t in enumerate(ts.split('|'),int(key)):
            if not t:continue
            src=rs[i]['source']
            assert src not in pairs,(n,i,src)
            pairs[src]=t
    lines=[]
    for s,v in pairs.items():
        ids=[str(r['id']) for r in rs if r['source']==s and r['status']=='pending']
        if ids:lines.append(','.join(ids)+' '+v)
    if lines:entries(n,'\n'.join(lines),'game_text')
