from workbench import ROOT, read, write, apply, bank_path
from text_policy import normalize_text

SOURCES={
'latios':'https://unite.pokemon.com/pt-br/pokemon/latios/',
'trevenant':'https://unite.pokemon.com/pt-br/news/trevenant-creates-creepy-curses-in-pokemon-unite/',
'tyranitar':'https://unite.pokemon.com/pt-br/news/tyranitar-shows-off-ancient-power-in-pokemon-unite/',
'azumarill':'https://unite.pokemon.com/pt-br/news/azumarill-offers-bubble-trouble-in-pokemon-unite/',
'mewtwo':'https://unite.pokemon.com/pt-br/news/celebrate-pokemon-unites-2nd-anniversary-with-mega-mewtwo-x/',
'empoleon':'https://unite.pokemon.com/pt-br/pokemon/empoleon/',
'clefable':'https://unite.pokemon.com/pt-br/news/clefable-and-the-season-11-battle-pass-are-now-available-in-pokemon-unite/',
'aegislash':'https://unite.pokemon.com/pt-br/news/battle-like-royalty-with-aegislash-in-pokemon-unite/',
'zoroark':'https://unite.pokemon.com/pt-br/news/the-illusion-fox-pokemon-zoroark-is-now-available-in-pokemon-unite/',
'buzzwole':'https://unite.pokemon.com/pt-br/news/buzzwole-is-ready-to-smack-down-in-pokemon-unite/'
}
official={26:'latios',30:'trevenant',37:'azumarill',45:'tyranitar',46:'mewtwo',61:'tyranitar',62:'tyranitar',67:'empoleon',98:'clefable',99:'aegislash',149:'zoroark',176:'aegislash',224:'buzzwole'}
bank=read(bank_path('game_text',96))
updates=[];terms=[]
for line in (ROOT/'references/ability_names.tsv').read_text(encoding='utf-8').splitlines():
    i,en,pt=line.split('|');i=int(i)
    assert bank['records'][i]['source']==en,(i,en)
    origin='official_game' if i in official else 'editorial'
    updates.append({'id':i,'source':en,'target':pt,
        'reason':f'Nome de habilidade {origin}; fonte/decisão em glossary_abilities_forms.json. Revisão independente pendente.'})
    terms.append({'id':i,'category':'ability','en':en,'pt':pt,'rendered_pt':normalize_text(pt),'origin':origin,
        **({'source':SOURCES[official[i]],'note':'Somente nomenclatura de UNITE; efeitos originais de Sun não alterados.'} if i in official else
           {'note':'Decisão editorial individual. Não alegar nomenclatura oficial; revisão independente pendente.'})})
assert len(updates)==232
apply('game_text',96,updates)
apply('game_text',96,[{'id':0,'target':'—','status':'preserved','reason':'Marcador de ausência de habilidade.'}])
supplement=ROOT/'glossary_abilities_forms.json'
previous=read(supplement) if supplement.exists() else {'schema_version':1,'entries':[]}
previous['entries']=[t for t in previous['entries'] if t.get('category')!='ability']+terms
previous['status']='draft_awaiting_independent_review'
previous['character_policy']='Entries pt preserve orthographic reference; rendered_pt follows user restriction.'
previous['nebby']={'en':'Nebby','pt':'Nebulino','origin':'community_reference',
    'sources':['https://bulbapedia.bulbagarden.net/wiki/Nebby','https://www.pokemythology.net/guia-de-episodios/temporada21/',
               'https://www.jbox.com.br/2021/09/23/pokemon-evolucoes-2-episodio-dublado-ja-esta-disponivel/'],
    'note':'Fontes independentes registram uso na dublagem brasileira; páginas oficiais PT inacessíveis. Não alegar verificação primária direta.'}
write(supplement,previous)
print('232 ability names translated; 13 primary official nomenclature references; remainder explicit editorial.')
