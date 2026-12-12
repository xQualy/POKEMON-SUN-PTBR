"""Independent source/target review of all233 records in Game97.

Reader: item_translation. Author of the draft: root. Visual fit remains pending.
"""
from workbench import ROOT,read,write,bank_path,apply
from text_codec import parse_string,control_signature

fixes={
5:r'Nao desmaia com um só golpe. Golpes de nocaute\ninstantaneo também nao podem derrubá-lo.',
54:r'Se o Pokémon usar um golpe, nao poderá\nusar golpes no turno seguinte.',
147:'Aumenta a chance de golpes de estado errarem.',
156:r'Reflete os golpes de estado,\nem vez de ser atingido por eles.',
158:'Dá prioridade a golpes de estado.',
180:r'O Pokémon passa seu item para\num aliado que consumiu o item que segurava.',
208:r'Com muitos PS, o Pokémon forma\num cardume poderoso. O cardume se desfaz\nquando seus PS estao baixos.',
215:r'Se for nocauteado, causa ao atacante dano\nigual aos PS que tinha antes do golpe final.',
}
b=read(bank_path('game_text',97)); updates=[]
for r in b['records']:
    if r['status']!='translated':continue
    t=fixes.get(r['id'],r['target'])
    assert control_signature(parse_string(r['source']))==control_signature(parse_string(t)),r['id']
    updates.append({'id':r['id'],'source':r['source'],'target':t,'status':'reviewed','reviewed_by':'item_translation',
       'reason':'Revisão independente de cada par original/alvo: efeitos da habilidade, condições, alvos, números, negações e nomes conferidos contra Sun. Não constitui teste visual.'})
apply('game_text',97,updates)
write(ROOT/'reports/ability_descriptions_review.json',{'bank':97,'reader':'item_translation','entries_reviewed':len(updates),'corrected_ids':list(fixes),
    'notes':['Truant: evita implicar que repetir o mesmo golpe seria permitido no turno de descanso.','Symbiosis: explicita consumo do item, em vez de mero uso.','Golpes de estado uniformizados com terminologia usada nos itens.','Schooling: deixa explícito que o cardume se desfaz.','Innards Out: PS anteriores ao golpe final pertencem ao Pokémon nocauteado.','Ability names in96 cross-checked but not marked reviewed by this task.'],'runtime_tested':False,'visual_fit_checked':False})
print('Reviewed Game97:',len(updates),'entries')
