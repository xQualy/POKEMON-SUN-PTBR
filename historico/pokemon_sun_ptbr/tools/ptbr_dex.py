from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
import sys,textwrap
from story_batch import control_signature,parse_string
from text_policy import normalize_text
def pending():
    names=read(bank_path('game_text',55))['records']
    banks=[read(bank_path('game_text',n))['records'] for n in (119,120)]
    for i,(a,b) in enumerate(zip(*banks)):
        if 'pending' not in [a['status'],b['status']]:continue
        print(i,names[i]['source'] if i<len(names) else '*',' | '.join(r['source'].replace(r'\n',' ') if r['status']=='pending' else 'OK' for r in (a,b)))
def dex(text):
    for j,n in enumerate((119,120)):
        rs=read(bank_path('game_text',n))['records']
        m={}
        for row in text.strip().splitlines():
            key,v=row.split(' ',1)
            i=int(key)
            assert v.count('|')==1,i
            s=rs[i]['source']
            t=v.split('|')[j].strip()
            if not t:continue
            assert s and s not in m,(i,s)
            w=44
            while w<50 and len(textwrap.wrap(t,w,break_on_hyphens=False))>3:w+=1
            new=normalize_text(r'\n'.join(textwrap.wrap(t,w,break_on_hyphens=False)))
            assert control_signature(parse_string(s))==control_signature(parse_string(new)),i
            m[s]=new
        updates=[dict(id=r['id'],source=r['source'],target=m[r['source']]) for r in rs if r['status']=='pending' and r['source'] in m]
        apply('game_text',n,updates)
        print(n,len(updates))
if __name__=='__main__' and len(sys.argv)>1:
    sys.stdout.reconfigure(encoding='utf-8')
    pending()
