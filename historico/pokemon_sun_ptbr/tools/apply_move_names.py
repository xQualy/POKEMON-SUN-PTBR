"""Apply individually inspected move names, with exact source identity checks."""
from workbench import ROOT, read, write, apply, bank_path
from collections import Counter

bank=read(bank_path('game_text',113))
mined=read(ROOT/'references/pogo_names/move_matches.json')
commit=(ROOT/'references/pogo_names/commit.txt').read_text(encoding='utf-8-sig').strip()
source_url=f'https://github.com/PokeMiners/pogo_assets/blob/{commit}/Texts/Latest%20APK/JSON/i18n_brazilianportuguese.json'
base_url='https://pokemongo.com/pt-BR/news/communitydayclassic-july-2025-eevee'
direct_official={192,247,276,331,352,387,473,503,94}
terms={}
for t in mined:
    terms[t['id']]={'id':t['id'],'en':t['en'],'pt':t['pt'],
        'category':'move','origin':'community_extracted_game',
        'source':source_url,'resource_ids':t['resource_ids'],
        'note':'Par EN/PT do mesmo recurso extraído de Pokémon GO e publicado por PokeMiners; identidade inglesa conferida com Sun. Fonte comunitária de texto do jogo, não verificação direta no aplicativo.'}
    if t['id'] in direct_official:
        terms[t['id']].update(origin='official_game',source=base_url,
            note='Nome corroborado em publicação oficial de Pokémon GO; somente nomenclatura, não a mecânica de GO.')
for line in (ROOT/'references/move_editorial.tsv').read_text(encoding='utf-8').splitlines():
    i,en,pt=line.split('|')
    i=int(i)
    assert i not in terms
    terms[i]={'id':i,'en':en,'pt':pt,'category':'move','origin':'editorial',
        'note':'Decisão editorial individual a partir do nome e função do golpe de Sun; revisão independente pendente. Não apresentada como tradução oficial.'}
assert set(terms)==set(range(1,720))
# Orthographic discrepancies were resolved explicitly, not by corpus replacement.
terms[308].update(pt='Hidrocanhão',origin='official_game',
    source='https://pokemongo.com/pt-BR/news/community-day-december-2025',
    note='Grafia unida da publicação oficial mais recente tem preferência ao Hidro Canhão do arquivo comunitário.')
terms[620].update(pt='Ascensão do Dragão',origin='editorial_orthography',
    note='Correção ortográfica da forma Ascenção encontrada no arquivo extraído; o nome e a mecânica são preservados.')
terms[664].update(pt='Ária Cintilante',origin='editorial_orthography',
    note='Acentuação portuguesa do substantivo ária; arquivo extraído traz Aria Cintilante.')
updates=[]
for i,t in sorted(terms.items()):
    r=bank['records'][i]
    assert r['source']==t['en'],(i,r['source'],t['en'])
    if r['status'] in ('pending','translated'):
        updates.append({'id':i,'source':t['en'],'target':t['pt'],
            'reason':f'Nome de golpe: {t["origin"]}; decisão e referência em glossary_names.json. Revisão independente pendente.'})
apply('game_text',113,updates)
apply('game_text',113,[{'id':0,'target':'———','status':'preserved',
    'reason':'Marcador de ausência de golpe, sem conteúdo linguístico.'}])
write(ROOT/'glossary_names.json',{'schema_version':1,
    'scope':'Nomes de golpes do banco113. Acrescentar categorias adicionais sem apagar este mapeamento.',
    'status':'draft_awaiting_independent_review',
    'sources':{'pogo_extraction':source_url,'pogo_commit':commit,
       'pogo_repository':'https://github.com/PokeMiners/pogo_assets',
       'official_eevee':base_url},
    'entries':list(terms.values())})
print({'moves_translated':len(updates),'provenance':dict(Counter(t['origin'] for t in terms.values()))})
