from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [104]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''399 Posso até ter esquecido a bermuda, mas se\nprepare! Eu e meus Pokémon estamos no pique!
407 Só precisamos ficar ainda mais fofos\ne fortes!
457 Em quem vou descontar essa tristeza de ter\nperdido? Que fase a minha e a da Equipe Skull!
481 Fico de pescoco esticado, esperando cair\nalgum Pokémon Meteorito.\r\nIsso aí, estico feito Turtonator!
496 O chefe é um completo valentao, e eu sou\num Recruta pela metade.\c\nTem hora que quero quebrar o mundo todo,\nmas sempre fico com medo dele.'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das falas de Treinadores em sequência, com foco em voz, humor, sentido e resultado de batalha.',ids=range(390,527))
