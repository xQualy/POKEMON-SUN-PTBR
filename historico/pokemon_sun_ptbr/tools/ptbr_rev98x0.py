from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [98]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''1 Sim... Desabrochei de vez...
2 Toda flor que se abre um dia cai...\nParece que é coisa do destino...
3 Deixe comigo! Vou mostrar como é lindo\nver meu talento florescer!
50 Ainda nao tenho meus próprios Pokémon.\nPedi os do meu irmao mais velho emprestados.
102 Batalhar é como escalar uma montanha.\nNos dois casos, a subida é íngreme!
110 Sim, chefe! Já está na hora\ndo treino de pancadaria?
120 Nao, nao estou enrolando no trabalho!\nSó dei uma esticadinha no almoco!'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das falas de Treinadores em sequência, com foco em voz, humor, sentido e resultado de batalha.',ids=range(0,140))
