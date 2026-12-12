from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [98]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''570 As maos doem de caibra e os pés estao\ncheios de bolhas. Mesmo assim, devo dancar.
588 Nem sei seu nome, jovem Treinador,\nmas vou fazer dupla com você!
606 Você deu azar. Fico pensando também...\nPra que será que os Pokémon vieram ao mundo?
625 Ah, entendi! Você quer acao, né?\nBota fogo nisso! Já estou em chamas!
677 Nao aguento mais a cobranca dos meus pais\ne professores. Esperam demais de mim!
693 Ainda nem sei pra que viajar, e você foi\nchamar justo este velho andarilho...'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das falas de Treinadores em sequência, com foco em voz, humor, sentido e resultado de batalha.',ids=range(565,700))
