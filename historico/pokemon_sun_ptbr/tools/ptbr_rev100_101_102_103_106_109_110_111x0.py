from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [100,101,102,103,106,109,110,111]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''100.21 Posto de Turismo
100.31 Pousada de Estrada
100.32 Bufê de Batalha
100.55 Vila antiga onde as tradicoes passam de\ngeracao em geracao. Os moradores daqui\ntêm uma forte ligacao com Tapu Koko.
100.60 Um lugar repleto de flores amarelas. Aqui\nvocê pode colher o néctar que Oricorio\ntanto adora.
100.70 O maior resort de Alola. As reservas do\nhotel se esgotam com um ano de antecedência.
100.76 A presenca do Domo da Batalha Real fez\nesta avenida crescer tanto que parece\numa rua de cidade grande.
100.99 Um lugar repleto de flores vermelhas. Aqui\nvocê pode colher o néctar que Oricorio\ntanto adora.
100.101 Uma cidade de arquitetura singular, com\nforte influência oriental.
100.105 A Usina Geotérmica fica nesta montanha\ne fornece quase toda a energia elétrica\nconsumida na Ilha Ula’ula.
100.110 Mansao abandonada por um morador rico.\nHá quem a chame de “Castelo Suspeito”.
100.115 Um lugar repleto de flores roxas. Aqui\nvocê pode colher o néctar que Oricorio\ntanto adora.
100.121 A costa nordeste da Ilha Poni atrai\nmuitos visitantes que vêm apreciar a\nvista das águas cristalinas.
100.128 Caverna que leva às profundezas da terra.\nNinguém sabe de onde vem o nome\nde “Determinacao”.
102.35 Você registrou todos os Pokémon\nda Ilha Melemele!
102.37 Você registrou todos os Pokémon\nda Ilha Akala!
102.39 Você registrou todos os Pokémon\nda Ilha Ula’ula!
102.41 Você registrou todos os Pokémon\nda Ilha Poni!
103.57 Característica: Irrita-se com facilidade
103.62 Característica: Nao desiste fácil
103.85 “De olho no Ovo”\nDá para ouvir sons lá de dentro!\nEste Ovo vai eclodir em breve!
103.86 “De olho no Ovo”\nParece que se mexe de vez em quando.\nTalvez esteja perto de eclodir.
103.87 “De olho no Ovo”\nQue Pokémon vai sair deste Ovo?\nAinda nao parece perto de eclodir.
103.88 “De olho no Ovo”\nParece que ainda vai demorar bastante\npara este Ovo eclodir.
109.1 Golpe muito atraente, mas deixa o usuário\nmais vulnerável a sustos depois de usá-lo.
110.11 Atq. Esp.'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao de mapa, classes como rótulos genéricos, Passaporte, natureza, eclosao e efeitos nos concursos.',ids=range(0,10000))
