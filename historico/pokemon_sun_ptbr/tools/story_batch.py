"""Per-entry story drafting and structural checks; does not approve linguistics."""
import sys
from workbench import read, write, bank_path, apply, ROOT
from text_codec import parse_string, control_signature, inspect_branches, make_branch
from text_policy import normalize_text

def put(bank, texts, preserved=()):
    b=read(bank_path('story_text',bank))
    updates=[]
    for ident,target in texts.items():
        r=b['records'][ident]
        if r['status']!='pending': continue
        target=normalize_text(target)
        old,new=parse_string(r['source']),parse_string(target)
        assert control_signature(old)==control_signature(new),(bank,ident,'controls')
        inspect_branches(new)
        u={'id':ident,'source':r['source'],'target':target}
        if ident in preserved:
            assert target==normalize_text(r['source'])
            u.update(status='preserved',reason='Vocalizacao de Pokemon ou nome proprio preservado apos leitura em contexto.')
        updates.append(u)
    apply('story_text',bank,updates)
    print(bank,len(updates))

if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    for bank in range(int(sys.argv[1]),int(sys.argv[-1])+1):
        b=read(bank_path('story_text',bank))
        print('BANK',bank)
        for r in b['records']:
            if r['status']=='pending': print(str(r['id'])+' '+r['source'])
