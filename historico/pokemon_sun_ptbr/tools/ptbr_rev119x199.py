from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [119]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''210 Suas armas sao a mandíbula bem\ndesenvolvida e as presas pesadas.\nRaramente morde sem ser provocado.
318 Cada cardume tem seu território. Quando\nsurge um intruso, os membros do cardume\nmostram as presas e atacam sem piedade.
351 Muda de forma conforme o clima. Variacoes\nde temperatura ou de umidade parecem\nafetar sua estrutura celular.
359 Antigamente, diziam que trazia desgracas.\nPor causa dessa supersticao, passou a ser\nodiado e foi expulso para as montanhas.'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das descricoes da Pokédex em relacao ao original, incluindo habitat, comportamento, formas e medidas.',ids=range(199,361))
