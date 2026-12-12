"""Explicit names restored after latest user instruction; scoped known rows."""
from workbench import read,apply,bank_path
rows={62:[29],70:[2],83:[5],104:[0,2,5,13],111:[9,10,18],114:[9],115:[16],116:[4,5,7]}
for b,ids in rows.items():
    bank=read(bank_path('story_text',b))
    updates=[]
    for i in ids:
        r=bank['records'][i]
        assert 'Nebby' in r['source']
        if r['target'] and 'Nebulino' in r['target']:
            updates.append({'id':i,'source':r['source'],'target':r['target'].replace('Nebulino','Nebby'),
                            'status':'translated','override_review':True,
                            'reason':'Nome Nebby restaurado conforme instrucao mais recente do usuario; revisao independente pendente.'})
    apply('story_text',b,updates)
    print(b,len(updates))
b=read(bank_path('story_text',121))
r=b['records'][13]
if r['target'] and 'Nulo' in r['target']:
    apply('story_text',121,[{'id':13,'source':r['source'],'target':r['target'].replace('Nulo','Null'),'status':'translated'}])
