"""Item descriptions authored against Sun's exact generation-specific source.

Read ID-bound TSV batches; reuse only byte-identical descriptions within this
item-description bank. Every reuse preserves its own record identity.
"""
from workbench import ROOT,read,write,bank_path,apply
from text_policy import normalize_text
from text_codec import parse_string,control_signature,inspect_branches
from collections import Counter

def main():
    bank=read(bank_path('game_text',35)); terms={}
    for p in sorted((ROOT/'references/item_descriptions').glob('*.tsv')):
        for line in p.read_text(encoding='utf-8').splitlines():
            if not line or line.startswith('#'):continue
            i,t=line.split('|',1);i=int(i)
            assert i not in terms,(p,i)
            terms[i]=normalize_text(t)
    exact={}
    for i,t in terms.items():
        src=bank['records'][i]['source']
        assert src not in exact or exact[src]==t,(i,src)
        exact[src]=t
    rows=[];reused=[]
    for r in bank['records']:
        src=r['source'];i=r['id']
        if src in ('???',r'-\n-\n-'):
            target,status,reason=src,'preserved','Marcador técnico original de posição de item não usada; sem texto linguístico.'
        elif i in terms or src in exact:
            target=terms.get(i,exact[src]);status='translated'
            reason='Descrição traduzida em contexto do item; efeitos, valores e condições preservados. Revisão independente e largura pendentes.'
            if i not in terms:reused.append(i)
        else:continue
        units=parse_string(target); orig=parse_string(src)
        assert control_signature(units)==control_signature(orig),i
        inspect_branches(units)
        rows.append({'id':i,'source':src,'target':target,'status':status,'reason':reason})
    apply('game_text',35,rows)
    remaining=[r['id'] for r in read(bank_path('game_text',35))['records'] if r['status']=='pending']
    write(ROOT/'reports/item_descriptions_translation.json',{'authored_descriptions':len(terms),'exact_duplicate_reuse_ids':reused,'applied':len(rows),'remaining_ids':remaining,'independently_reviewed':False})
    print('Item descriptions:',len(rows),'applied;',len(remaining),'remaining')

if __name__=='__main__':main()
