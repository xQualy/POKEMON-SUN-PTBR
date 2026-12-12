from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [104]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''824 Sou um Rapaz Punk! Que punk seria eu\nse desistisse assim?
827 Que ruuuim!
840 Treinei tanto e ainda nao consigo vencer\nesse rival! Só me resta criar coragem!
843 Quero criar coragem! Mostre aí dois\nPokémon saudáveis.
887 Aqui o Jardim de Malie se chama\nJardim da Pepita!\c\nDerrote nós cinco e ganhe\num prêmio fabuloso!\c\nAcha que dá conta?
914 Se os pistoes de Pré-escolar param, meus\nPokémon botam tudo pra funcionar de novo!'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das falas de Treinadores em sequência, com foco em voz, humor, sentido e resultado de batalha.',ids=range(784,10000))
