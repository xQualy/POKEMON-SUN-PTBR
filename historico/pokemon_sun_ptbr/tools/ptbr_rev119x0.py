from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [119]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''10 Ao ser atacado por Pokémon pássaros, solta\num cheiro fortíssimo pelas antenas para se\ndefender. Mesmo assim, costuma virar presa.
19 Seus incisivos crescem a vida toda. Se o\nTreinador nao lhe der uma lima para roer,\nataca batentes, pés de mesa e o que achar.
52 Passa o dia deitado e só se anima ao\nentardecer. Durante a noite, percorre a\ncidade em busca de moedas perdidas.
60 A espiral que se vê através da pele da\nbarriga é formada pelos órgaos internos.\nSe ficar esbranquicada, é sinal de doenca.
74 É fácil pegar este Pokémon de corpo redondo,\nmas ele é duro e pesado. É perigoso brincar\ncom ele como se fosse uma bola de neve.
75 Adora pedras cobertas de musgo. Pode\ndevorar uma tonelada por dia, fazendo\num barulhao ao mastigar.'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das descricoes da Pokédex em relacao ao original, incluindo habitat, comportamento, formas e medidas.',ids=range(0,90))
