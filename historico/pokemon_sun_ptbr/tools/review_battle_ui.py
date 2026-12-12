"""One-time independent review of translated battle/online menus."""
from workbench import ROOT, read, write, bank_path, apply

dest=ROOT/'reports/battle_ui_review.json'
if dest.exists(): raise SystemExit('Review already recorded; preserve later work.')
reviewer='/root/codec_and_qa'
corrections={
  (3,7):'♪ “Administradora da Equipe Skull”',
  (5,108):r'Desculpe. Você atingiu o numero maximo\nde batalhas do dia.\c\nNao sera possivel batalhar mais hoje.\c',
  (8,49):r'Videos de Batalha selecionados: [VAR NUM3(0000)].\nDeseja mesmo excluir?',
  (8,95):'Derrota por sua desistência',
}
approved=[]
preserved_checked=[]
pending=[]
for bank in (3,5,6,7,8,9,11,33,64):
    b=read(bank_path('game_text',bank))
    updates=[]
    for r in b['records']:
        key=f'game_text/{bank}/0/{r["id"]}'
        if r['status']=='translated':
            updates.append({'id':r['id'],'source':r['source'],
               'target':corrections.get((bank,r['id']),r['target']),
               'status':'reviewed','reviewed_by':reviewer,
               'reason':'Revisao independente de sentido, regras, valores, nomes, controles e naturalidade; politica de caracteres aplicada; interface em execucao ainda nao verificada.'})
            approved.append(key)
        elif r['status']=='preserved': preserved_checked.append(key)
        elif r['status']=='pending': pending.append(key)
    apply('game_text',bank,updates,reviewer=reviewer)
write(dest,{'reviewer':reviewer,'reviewed_count':len(approved),'reviewed_entries':approved,
            'preserved_entries_checked':preserved_checked,'pending':pending,
            'corrections':{f'{k[0]}/{k[1]}':v for k,v in corrections.items()},
            'runtime_tested':False,
            'notes':['Original legacy URLs retained; translation does not restore online services.',
                     'Numeric storage labels checked against each original ID.',
                     'Pure keyboard characters, values and variable-only entries retained.',
                     'Team Skull Admin is Plumeria, the female administrator; title localized accordingly.']})
print({'reviewed':len(approved),'pending':pending})
