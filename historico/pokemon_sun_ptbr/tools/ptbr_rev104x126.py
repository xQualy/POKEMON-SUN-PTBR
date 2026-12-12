from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [104]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''136 Você venceu o único Garoto Anthony\nde Alola! Você é demais!
169 Foi uma bela luta e você venceu por mérito\npróprio! Que batalha! Estou ótimo! Uhu!
179 Um mais um dá dois, mas também pode\ndar três ou quatro.
182 Você só tem um Pokémon?\nSó com um nao dá pra batalhar.
236 Se seus Pokémon estiverem de bom humor\nao usar os golpes, é só pegar o embalo!
244 Na beira da água, fui por água abaixo!
245 O que um biquíni tem a ver com uma\nbatalha Pokémon? Nadinha!'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das falas de Treinadores em sequência, com foco em voz, humor, sentido e resultado de batalha.',ids=range(126,263))
