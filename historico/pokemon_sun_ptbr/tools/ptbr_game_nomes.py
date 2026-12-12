from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
import re
from story_batch import parse_string,control_signature
from workbench import ROOT
def mapped(n,table,keep=''):
    todo=[]
    for r in read(bank_path('game_text',n))['records']:
        if r['status']!='pending': continue
        s=r['source']
        if not keep:assert s in table,s
        t=table.get(s,s)
        u=dict(id=r['id'],source=s,target=t)
        if t==s:u.update(status='preserved',reason=keep or 'Termo ou nome próprio com grafia equivalente em português.')
        todo.append(u)
    apply('game_text',n,todo)
    print(n,len(todo))
names={'Mom':'Mae','Lillie':'Lílian','Gladion':'Gladio','Lusamine':'Samina','Wicke':'Lara','Queen':'Rainha','The Royal':'Royal Mascarado','Grunt':'Recruta','Grunt A':'Recruta A','Grunt B':'Recruta B','Employee':'Funcionário','Oak':'Carvalho'}
for n in [58,86,105]:mapped(n,names,'Nome próprio de personagem ou identificador original da lista de nomes.')
mapped(65,{r['source'][:-6]:r['target'].removeprefix('Fruta ') for r in read(bank_path('game_text',36))['records'] if r['source'].endswith(' Berry')})
classes="""Pokémon Trainer|Treinador Pokémon
Youngster|Garoto
Lass|Garota
Ace Trainer|Treinador de Elite
Preschooler|Pré-escolar
Beauty|Beldade
Swimmer|Nadador
Black Belt|Faixa-Preta
Scientist|Cientista
Punk Guy|Rapaz Punk
Backpacker|Mochileiro
Punk Girl|Garota Punk
Sightseer|Turista
Veteran|Veterano
Rising Star|Estrela em Ascensao
Madame|Madame
Gentleman|Cavalheiro
Hiker|Montanhista
Collector|Colecionador
Pokémon Breeder|Criador Pokémon
Team Skull|Equipe Skull
Island Kahuna|Kahuna da Ilha
Office Worker|Auxiliar de Escritório
Youth Athlete|Jovem Atleta
Teacher|Professora
Captain|Capitao
Trial Guide|Guia de Teste
Police Officer|Policial
Dancer|Dancarina
Cook|Cozinheiro
Bellhop|Mensageiro
Firefighter|Bombeiro
Janitor|Zelador
Worker|Operário
Fisherman|Pescador
Golfer|Golfista
Aether President|Presidente da Aether
Aether Branch Chief|Chefe de Filial da Aether
Aether Foundation|Fundacao Aether
Team Skull Boss|Chefe da Equipe Skull
Team Skull Admin|Admin da Equipe Skull
Elite Four|Elite dos Quatro
Pro Wrestler|Lutador Profissional
Pokémon Center Lady|Atendente do Centro Pokémon
Pokémon Professor|Professor Pokémon
Principal|Diretor
GAME FREAK|GAME FREAK
Twins|Gêmeas
Rising Star Duo|Dupla em Ascensao
Punk Pair|Dupla Punk
Karate Family|Família do Caratê
Swimmers|Nadadores
Ace Duo|Dupla de Elite
Honeymooners|Casal em Lua de Mel
Veteran Duo|Dupla Veterana
Athletic Siblings|Irmaos Atletas
Swimmer Girls|Nadadoras
Golf Buddies|Amigos do Golfe
Battle Legend|Lenda das Batalhas"""
ct=dict(x.split('|') for x in classes.splitlines())
for x in 'Eevee Flareon Espeon Leafeon Sylveon Umbreon Vaporeon Jolteon Glaceon'.split():ct[x+' User']='Especialista em '+x
mapped(106,ct)
for bank,i in [(0,61),(603,1),(603,2)]:
    r=read(bank_path('story_text',bank))['records'][i]
    if 'Dominante' in r['target']:apply('story_text',bank,[dict(id=i,target=r['target'].replace('Dominantes','Totem').replace('Dominante','Totem'))])
for f in sorted((ROOT/'translations/game_text').glob('*.json')):
    b=read(f)
    updates=[]
    for r in b['records']:
        s=r['source']
        if r['status']=='pending' and re.fullmatch(r'(?:(?:\[VAR [^]]+\])|[ \t　]|\\n|[♂♀/…—%.,:!?-])+',s) and not any(x in s for x in ('NUMBRNCH','GENDBR')):
            updates.append(dict(id=r['id'],source=s,target=s,status='preserved',reason='Somente variáveis, símbolos ou separadores de interface.'))
    if updates:
        apply('game_text',b['bank'],updates)
        print(b['bank'],len(updates))
