from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [104]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''297 Que pena! Só você vai se deliciar\ncom essa comida de dar água na boca.
298 Que pena! Só você vai se deliciar\ncom essa comida de dar água na boca.
322 Qual é, mano?! Eu entro na luta é pra ganhar!
334 Humpf...
346 Nao fui eu que apanhei! Foram meus\nPokémon, né? Você também acha, né?'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das falas de Treinadores em sequência, com foco em voz, humor, sentido e resultado de batalha.',ids=range(263,390))
