from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [98]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''295 Ah, como é bom dar uma escapada\ndo trabalho pra batalhar.
298 Escapei do trabalho de novo pra vir aqui.\nNao conta pra ninguém.
329 Grrr... Vou guardar essa mágoa...\nAté o último dia da minha vida...
352 Pelo visto, terminei três tacadas\nacima do par...
400 Cuidar de Pokémon da manha até a noite!\nA vida de quem cria Pokémon é dura!
416 Se você trabalha de graca e ainda dá o\nmelhor de si, vao se aproveitar de você.'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das falas de Treinadores em sequência, com foco em voz, humor, sentido e resultado de batalha.',ids=range(290,420))
