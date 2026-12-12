"""Apply manually authored, source-specific Gen VII move descriptions.

The text file contains one complete translation per inspected ID. Exact original
description reuse is restricted to this same description bank and logged by ID.
Line count is preserved; visual width still requires a separate review.
"""
import re
from workbench import ROOT,read,write,apply,bank_path
from text_policy import normalize_text
from text_codec import parse_string,control_signature,inspect_branches
from pokemon_name_policy import ensure_names

def wrap(text,n):
    if not n:return text
    words=re.findall(r'(?:\[[^\]]+\]|[^ ])+',text)
    weights=[len(re.sub(r'\[[^\]]+\]','xxxxxxxxxx',w))+1 for w in words]
    total=sum(weights);out=[];acc=0;cut=1
    for i,(word,w) in enumerate(zip(words,weights)):
        if i and cut<=n and acc>=total*cut/(n+1):out.append(r'\n');cut+=1
        elif i:out.append(' ')
        out.append(word);acc+=w
    assert cut==n+1,(text,n)
    return ''.join(out)

def main():
    rows=read(bank_path('game_text',112))['records']
    moves=read(bank_path('game_text',113))['records']
    def move_name(m):
        name=moves[int(m[1])]
        assert name['status']=='reviewed',m[1]
        return name['target']
    templates={}
    for line in (ROOT/'references/move_descriptions_manual.tsv').read_text(encoding='utf-8').splitlines():
        if not line or line.startswith('#'):continue
        ident,target=line.split('|',1);ident=int(ident)
        source=rows[ident]['source']
        assert source not in templates,(ident,'Duplicate authored source')
        templates[source]=(ident,target)
    updates=[];reuse=[]
    for r in rows:
        if r['status'] != 'pending' or r['source'] not in templates:continue
        origin,target=templates[r['source']]
        assert not any(t in r['source'] for t in (r'\r',r'\c')),(r['id'],'Non-line display command')
        target=re.sub(r'\{M(\d+)\}',move_name,target)
        target=normalize_text(wrap(target,r['source'].count(r'\n')))
        a=parse_string(r['source']);b=parse_string(target)
        assert control_signature(a)==control_signature(b),r['id']
        inspect_branches(b)
        ensure_names(r['source'],target,'game_text',112,r['id'])
        updates.append({'id':r['id'],'source':r['source'],'target':target,'status':'translated',
          'reason':f'Descrição do golpe traduzida individualmente a partir da entrada112/{origin}. Efeitos, alvos e números da fonte Sun mantidos; reutilização somente com descrição original integralmente idêntica neste banco. Revisão independente e adequação visual pendentes.'})
        if origin!=r['id']:reuse.append({'id':r['id'],'same_source_as':origin})
    apply('game_text',112,updates)
    write(ROOT/'reports/move_descriptions_draft.json',{'authored_source_descriptions':len(templates),
      'applied':len(updates),'exact_duplicate_reuse':reuse,'independent_review':False,'visual_fit_tested':False,'runtime_tested':False})
    print('Authored:',len(templates),'Applied:',len(updates),'Exact reuse:',len(reuse))
if __name__=='__main__':main()
