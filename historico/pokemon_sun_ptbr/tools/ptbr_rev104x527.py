from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [104]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''583 Droga! Meus Pokémon perdem tanto\npor minha culpa.
593 Pra formar uma boa dupla, eu e meu Pokémon\nbatalhamos até respirar no mesmo ritmo.
615 Uau, você tem forca de sobra...\nSó me resta admitir a derrota!
643 Me isolei nesta caverna em busca dos\nsegredos das batalhas.\c\nSe nao se importar, por favor, batalhe\ncom meus queridos Pokémon!'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das falas de Treinadores em sequência, com foco em voz, humor, sentido e resultado de batalha.',ids=range(527,656))
