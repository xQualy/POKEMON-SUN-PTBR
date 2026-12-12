from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [385,386,387,388,389,390,391]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''385.28 ve-lo=>vê-lo
387.5 O que?!=>O quê?!
387.11 He, he!/Com o dinheiro da venda da pedra, vou\nencher meus Pokémon de malasadas!
388.17 Sua equipe é fantástica mesmo, nao é?/Só de dizer os nomes dos seus Pokémon,\nmeu coracao se enche de alegria!
389.0 Estava esperando por você!/Vou explicar como funciona a\nUnidade de Recomposicao.@
390.0 Chamam este lugar de Ponte Pepita!/Venca os cinco Treinadores da ponte\ne ganhe um prêmio incrível!/Acha que dá conta?
390.1 premio=>prêmio
390.8 Ei! Ei! EI!/Nao me ouviu? Tem um prêmio pra quem\nderrotar a gente!/Tem que vencer os cinco Treinadores\nda ponte, sua anta!
391.1 Que honra para mim e para a escola!/Quem diria que um dia teríamos entre os\nalunos um capitao e quem venceu a Liga!
391.5 Se eu vencer @eleela, a diretora da escola\nterá superado quem venceu a Liga!/E, mesmo se eu perder, a escola vai poder\nse gabar de ter formado quem levou o título!/Ah, é bom demais! Bom demais! Ho, ho, ho!\nNao consigo tirar esse sorriso bobo do rosto!'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  v=v.replace('~',r'\r\n').replace('/',r'\c\n')
  if '=>' in v:
   a0,b0=v.split('=>',1)
   assert a0 in rs[i]['target'],(n,i)
   fix[i]=rs[i]['target'].replace(a0,b0)
   continue
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['target']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao bilíngue de diálogos e mensagens em contexto, incluindo sentido, voz e concordancia.',category='story_text',ids=range(0,10000))
