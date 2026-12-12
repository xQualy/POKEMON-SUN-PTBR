"""Recorded, entry-by-entry review of inventory UI banks 1, 2 and 4.

This one-time review script refuses to run after its review record exists.
Corrections address control order, dynamic gender, concise labels and prose.
It does not claim runtime layout verification.
"""
from collections import Counter
from workbench import ROOT, read, write, bank_path, apply

report_path=ROOT/'reports/inventory_ui_review.json'
if report_path.exists():
    raise SystemExit('Review already recorded; do not overwrite later editing/review work.')

corrections={
    33:'Mover para Espaço Livre',
    54:'Itens organizados do mais novo ao mais antigo!',
    66:'[VAR PKNICK(0000)] se recuperou do desmaio!',
    67:'[VAR PKNICK(0000)] se curou do envenenamento.',
    68:'[VAR PKNICK(0000)] se curou da paralisia.',
    72:'[VAR PKNICK(0000)] está saudável de novo.',
    73:r'[VAR PKNICK(0000)] teve seu valor base\nde [VAR EVSTAT(0001)] aumentado!',
    74:r'A amizade de [VAR PKNICK(0000)] aumentou.\c\nPorém, seu valor base de [VAR EVSTAT(0001)] caiu!',
    75:r'[VAR PKNICK(0000)] adora você!\c\nPorém, seu valor base de [VAR EVSTAT(0001)] caiu!',
    76:r'A amizade de [VAR PKNICK(0000)] aumentou.\c\nSeu valor base de [VAR EVSTAT(0001)] não pode cair mais.',
    95:r'[VAR ITEMPLUR1][VAR ITEM2(0000)]:\nque quantidade deseja vender?',
    101:'Não é possível usar isso no Pokémon fora de combate.',
    102:'Não é possível fundir com esse Pokémon fora de combate.',
    103:'Não é possível fundir com esse Pokémon.',
    104:'Não é possível fundir com um Ovo.',
    125:'Aprende!',126:'[VAR COLOR(0001)]Não aprende![VAR COLOR(0000)]',
    128:'Pode!',129:'[VAR COLOR(0001)]Não pode![VAR COLOR(0000)]',
}
new_drafts={79:'O Compart. Exp. foi ativado.',80:'O Compart. Exp. foi desativado.',
            111:r'Só um Zygarde com a habilidade Agregação\nde Poder pode mudar de forma.'}
reviewer='/root/codec_and_qa'
reviewed=[]
for bank in (1,2,4):
    b=read(bank_path('game_text',bank))
    updates=[]
    for r in b['records']:
        if r['status']=='translated':
            target=corrections.get(r['id'],r['target']) if bank==1 else r['target']
            updates.append({'id':r['id'],'source':r['source'],'target':target,'status':'reviewed',
                'reason':'Revisão individual: sentido, português, terminologia e comandos conferidos; validação visual em execução ainda pendente.',
                'reviewed_by':reviewer})
            reviewed.append(f'game_text/{bank}/0/{r["id"]}')
    apply('game_text',bank,updates,reviewer=reviewer)
    if bank==1:
        apply('game_text',bank,[{'id':i,'target':t,'status':'translated',
                 'reason':'Termo resolvido pelo glossário; tradução nova na etapa de revisão, aguardando segunda leitura.'}
                 for i,t in new_drafts.items()])
        b=read(bank_path('game_text',bank))
        b['records'][26]['reason']='Literal isolado "l"; função de interface/abreviação não comprovada. Conferir contexto antes de preservar ou traduzir.'
        write(bank_path('game_text',bank),b)
summary={str(bank):dict(Counter(r['status'] for r in read(bank_path('game_text',bank))['records']))
         for bank in (1,2,4)}
write(report_path,{'reviewer':reviewer,'individually_reviewed_entries':reviewed,
                   'reviewed_count':len(reviewed),'bank_statuses':summary,
                   'new_drafts_requiring_second_read':['game_text/1/0/'+str(i) for i in new_drafts],
                   'pending':['game_text/1/0/26'],
                   'notes':['Control order fixed in entry73.',
                            'Neutral phrasing avoids unknown nickname/item gender.',
                            'Numbers, percent values, all WAIT/BE event commands and plural branch retained.',
                            'Visual layout is not approved by this linguistic/static review.']})
print(summary)
