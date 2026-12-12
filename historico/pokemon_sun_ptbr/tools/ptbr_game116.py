from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from workbench import ROOT,write
from text_policy import normalize_text
def dictionary(lang):
    d=read(ROOT/'references/pogo_names'/f'{lang}.json')['data']
    return dict(zip(d[::2],d[1::2]))
en,pt=dictionary('en'),dictionary('pt')
gl=[]
todo=[]
for r in read(bank_path('game_text',116))['records']:
    i,s=r['id'],r['source']
    k=f'pokemon_category_{i:04d}' if i!=803 else 'pokemon_category_0720_2652'
    if i:
        assert en[k]==s and pt[k],(i,s,k)
        t=pt[k]
        if i in [690,691]:t='Pokémon '+t
        assert t.startswith('Pokémon ')
        gl.append(dict(id=i,en=s,pt=t,rendered_pt=normalize_text(t),key=k))
    else:t='Pokémon ?????'
    if r['status']=='pending':
        todo.append(dict(id=i,source=s,target=t,reason='Categoria da Pokédex por correspondência exata EN/PT em glossary_categories.json.' if i else 'Categoria desconhecida.'))
apply('game_text',116,todo)
write(ROOT/'glossary_categories.json',dict(source='Extracao comunitária de Pokémon GO em references/pogo_names, mesma revisao de glossary_names.json.',commit=(ROOT/'references/pogo_names/commit.txt').read_text().strip(),notes='Banco 116. Categoria separada do nome da espécie. 690/691 recebem o prefixo Pokémon do original. 803 é a forma de Hoopa, localizada por texto e chave de forma.',entries=gl))
print(len(todo))
