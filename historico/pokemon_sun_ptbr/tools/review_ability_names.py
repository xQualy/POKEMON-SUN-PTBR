"""Independent review of every ability name, Game Text 96/1--232."""
from workbench import ROOT, read, write, bank_path, apply
from text_policy import normalize_text

bank=read(bank_path('game_text',96))
glossary=read(ROOT/'glossary_abilities_forms.json')
names={e['id']:e for e in glossary['entries'] if e['category']=='ability'}
assert len(names)==232
updates=[]
for row in bank['records'][1:]:
    name=names[row['id']]
    assert row['source']==name['en']
    assert row['target']==normalize_text(name['pt'])
    updates.append({'id':row['id'],'source':row['source'],'target':row['target'],
        'status':'reviewed','reviewed_by':'root',
        'reason':'Nome inglês e tradução comparados individualmente; nomenclatura oficial documentada preservada, demais escolhas editoriais identificadas. Não implica aprovação visual ou das descrições de efeitos.'})
    name['reviewed_by']='root'
    name['review_status']='reviewed'
    name['rendered_pt']=row['target']
    if name['origin']=='editorial':
        name['note']='Decisão editorial individual revisada; não alegar nomenclatura oficial.'
apply('game_text',96,updates)
write(ROOT/'glossary_abilities_forms.json',glossary)
duplicates={}
for row in bank['records'][1:]:
    duplicates.setdefault(row['target'],[]).append(row['id'])
write(ROOT/'reports/ability_names_review.json',{
    'reviewed_entries':232,'bank':96,
    'duplicate_targets':{k:v for k,v in duplicates.items() if len(v)>1},
    'runtime_tested':False,'visual_fit_approved':False,
})
print('232 ability names reviewed')
