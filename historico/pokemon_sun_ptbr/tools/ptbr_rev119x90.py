from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [119]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''113 Os ovos de Chansey sao ricos em nutrientes\ne estao entre os alimentos favoritos de\nmuitos Pokémon.
120 Muitos vivem à beira-mar. Quando anoitece,\num estranho brilho vermelho emana do\ncentro de seus corpos.
127 Agarra a presa com as pincas e a corta\nao meio. Apesar de poderoso, este Pokémon\nnao suporta o frio.
134 Suas células sao feitas de unidades que\nlembram moléculas de água. Vive perto da\nágua e costuma ser confundido com sereias.
142 Pokémon da era dos dinossauros. Usava\nos dentes serrilhados para despedacar\nsuas presas antes de devorá-las.
147 Cresce trocando de pele várias vezes.\nA pele que deixa para trás é curtida e\nusada para fazer botas de altíssimo luxo.
167 Muito paciente, espera com atencao que\nCutiefly, sua presa favorita, caia na teia.'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das descricoes da Pokédex em relacao ao original, incluindo habitat, comportamento, formas e medidas.',ids=range(90,199))
