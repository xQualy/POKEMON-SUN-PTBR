"""Explicit name-bank decisions; no substitutions in narrative text."""
from workbench import read, write, apply, bank_path, ROOT


def initial():
    glossary = read(ROOT/'glossary.json')
    species = read(bank_path('game_text',55))
    assert len(species['records']) == 803
    assert species['records'][0]['source'] == 'Egg'
    assert species['records'][772]['source'] == 'Type: Null'
    updates=[]
    for row in species['records']:
        if row['status'] != 'pending': continue
        if row['id'] == 0:
            updates.append({'id':0,'target':'Ovo','reason':'Descritor Egg, não nome de espécie; glossário central.'})
        else:
            assert 1 <= row['id'] <= 802
            assert row['source'] and '[' not in row['source'] and '\\' not in row['source']
            updates.append({'id':row['id'],'target':row['source'],'status':'preserved',
                'reason':'Nome próprio de espécie, ID da Pokédex nacional; grafia, sinais e pontuação preservados conforme política do glossário.'})
    apply('game_text',55,updates)
    natures=glossary['bank_plans']['87']['nature_map']
    bank=read(bank_path('game_text',87))
    apply('game_text',87,[{'id':r['id'],'target':natures[r['source']],
        'reason':'Nome de natureza conforme tabela editorial central; adjetivo feminino, sem alegação de tradução oficial.'}
        for r in bank['records'] if r['status']=='pending'])
    types={e['en']:e['pt'] for e in glossary['entries'] if e['category']=='type'}
    bank=read(bank_path('game_text',107))
    apply('game_text',107,[{'id':r['id'],'target':types[r['source']],
        'reason':'Nome de tipo conforme fontes oficiais registradas no glossário central.'}
        for r in bank['records'] if r['status']=='pending'])


if __name__=='__main__':
    initial()
