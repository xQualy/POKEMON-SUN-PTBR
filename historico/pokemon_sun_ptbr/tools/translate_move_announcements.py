"""Translate only exact, verified move-announcement templates.

Every move name was individually translated and independently reviewed in bank
113. Each record below must match its full original template and move ID; any
exception is left untouched for contextual review. This is not substring MT.
"""
from workbench import read,write,bank_path,apply,ROOT

names=read(bank_path('game_text',113))['records']
sources=('[VAR PKNAME(0000)] used {}!',
         'The wild [VAR PKNAME(0000)] used {}!',
         'The opposing [VAR PKNAME(0000)] used {}!',
         'Totem [VAR PKNAME(0000)] used {}!')
targets=('[VAR PKNAME(0000)] usou {}!',
         'O [VAR PKNAME(0000)] selvagem usou {}!',
         'O [VAR PKNAME(0000)] adversário usou {}!',
         'O [VAR PKNAME(0000)] Totem usou {}!')
report=[]
for bank in (13,14,19):
    b=read(bank_path('game_text',bank))
    updates=[]
    exceptions=[]
    for r in b['records']:
        if r['status']!='pending':continue
        i=r['id']
        if bank!=19 and i<4:
            assert r['source']=='!'
            updates.append({'id':i,'source':'!','target':'!','status':'preserved',
                'reason':'Marcador de ausência de golpe, apenas pontuação; sem palavra traduzível.'})
            continue
        if bank==19 and i==0:
            assert r['source']=='———'
            updates.append({'id':i,'target':'———','status':'preserved',
                'reason':'Marcador de ausência de golpe, sem conteúdo linguístico.'})
            continue
        move=names[i if bank==19 else i//4]
        assert move['status']=='reviewed',(bank,i,move['id'])
        z_prefix = bank in (14,19)
        plain = move['source'] if bank==19 else sources[i%4].format(move['source'])
        # Native Z attacks and one bank-specific Sunsteel Strike variant are
        # already written without Z- in the source. Preserve that distinction.
        if z_prefix and r['source']==plain:
            z_prefix=False
        expected=(('Z-' if z_prefix else '')+move['source']) if bank==19 else sources[i%4].format(('Z-' if z_prefix else '')+move['source'])
        if r['source']!=expected:
            exceptions.append({'id':i,'source':r['source'],'expected':expected})
            continue
        ptname=move['target']+(' Z' if z_prefix else '')
        target=ptname if bank==19 else targets[i%4].format(ptname)
        updates.append({'id':i,'source':expected,'target':target,'status':'reviewed',
          'reviewed_by':'root',
          'reason':f'Molde de anúncio/nome Z revisado; texto original integral e identidade do golpe {move["id"]} conferidos. Usa nome revisado em113; todas as variáveis mantidas. Adequação visual ainda pendente.'})
    apply('game_text',bank,updates)
    report.append({'bank':bank,'applied':len(updates),'exceptions':exceptions})
write(ROOT/'reports/move_announcement_review.json',report)
for x in report: print({'bank':x['bank'],'applied':x['applied'],'exceptions':len(x['exceptions']),'first_exceptions':x['exceptions'][:5]})
