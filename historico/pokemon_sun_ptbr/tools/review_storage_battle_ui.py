"""Source/target review of storage and in-battle menus, banks10/12."""
import re
from workbench import ROOT,read,write,bank_path,apply

changes={
 (10,228):'Agradeco!',
 (10,245):r'O item [VAR ITEM2(0000)] será retirado se\nvocê trocar o Pokémon. Tudo bem?',
}
stats={'Attack':'Ataque','Defense':'Defesa','Speed':'Velocidade','Sp. Atk':'Atq. Esp.','Sp. Def':'Def. Esp.'}
for r in read(bank_path('game_text',10))['records'][189:213]:
    m=re.fullmatch(r'(.+) grows faster\. (.+) grows slower\.',r['source'])
    if m:
        high,low=(stats[s] for s in m.groups())
        changes[10,r['id']]=f'Crescimento maior: {high.rstrip(".")}. Menor: {low.rstrip(".") }.'
total=0
pending=[]
for bank in (10,12):
    updates=[]
    for row in read(bank_path('game_text',bank))['records']:
        if row['status']=='pending':pending.append(f'{bank}/{row["id"]}')
        if row['status']!='translated':continue
        updates.append({'id':row['id'],'source':row['source'],
            'target':changes.get((bank,row['id']),row['target']),
            'status':'reviewed','reviewed_by':'root',
            'reason':'Revisão posterior com leitura individual original/alvo. Menus, instruções, condições, atributos e controles conferidos; largura visual pendente.'})
    apply('game_text',bank,updates)
    total+=len(updates)
write(ROOT/'reports/storage_battle_ui_review.json',{'reviewed_entries':total,
    'corrected_ids':[f'{b}/{i}' for b,i in changes],
    'pending_ids':pending,'pending_reason':'Letras isoladas L/l: função de interface ainda não comprovada.',
    'visual_fit_approved':False,'runtime_tested':False})
print(total,'UI records reviewed')
