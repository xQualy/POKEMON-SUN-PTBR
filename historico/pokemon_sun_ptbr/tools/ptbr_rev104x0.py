from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [104]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''33 Ah! Assim vou acabar me afastando\ndo meu Bonsly...
34 Quando os olhares de dois Treinadores\nPokémon se cruzam, é hora de batalhar!
54 Há vários tipos de Habilidades Pokémon.\c\nAlgumas têm efeito em batalha,\noutras fora dela!
106 Quem pesca pode ser chamado de\npescador ou até de mestre do anzol!'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das falas de Treinadores em sequência, com foco em voz, humor, sentido e resultado de batalha.',ids=range(0,126))
