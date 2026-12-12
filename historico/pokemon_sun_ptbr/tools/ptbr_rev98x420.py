from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [98]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''421 Assim como eu, meus amigos também\nse desviaram do bom caminho por aqui.
427 Você nao entende de cozinha, né?\nPra quem nao tem paladar, nao há o que fazer.
436 Nuahaha! Muito bem! Vou te temperar\ncom sal e pimenta!
495 Há quem dance e quem só assista.\nNa vida, em qual dos dois grupos você está?
515 Vou te fazer o favor de batalhar com você.\nNao vai nem me agradecer antes?
516 Fiz o favor de batalhar com você.\nNao tem nem um agrado pra me agradecer?
517 E-Eu fiz o favor de batalhar com você!\nNao podia pelo menos perder pra mim?
523 Eu aqui, você aqui... Dá pra gente\nficar um pouco mais à vontade.
548 Você entra com o esforco e eu com o talento.\nÉ só me dar apoio.'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das falas de Treinadores em sequência, com foco em voz, humor, sentido e resultado de batalha.',ids=range(420,565))
