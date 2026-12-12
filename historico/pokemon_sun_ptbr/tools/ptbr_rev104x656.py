from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [104]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''697 Descalco assim, a sola dos meus pés\nestá pegando fogo!
706 Você nem imagina como eu ligo pouco\npra vitória.
707 Esse meu jeito de Colecionador me complica.\c\nNao consigo ir pra outras ilhas sem antes\ncompletar a Pokédex da Ilha Ula’ula.
732 Essa frustracao que cresce dentro de mim...\nVou usá-la para me superar!'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das falas de Treinadores em sequência, com foco em voz, humor, sentido e resultado de batalha.',ids=range(656,784))
