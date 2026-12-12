from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [174,175,176,177,178,179]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''174.5 Posso nao ter a forca do meu avo, Hala.../Mas sei treinar @ e o resto da equipe\npra darem o melhor de si!@
175.4 Hum. Sim./Bem, as criancas sao tao frívolas e\ndispersas que nem param para pensar...~Aham! Quero dizer, prezam a liberdade./Mas quero ouvir um “Sim!” bem alto!\nVamos, estou esperando!@
175.11 Isso ai=>Isso aí
176.0 Dá pra acreditar que esse monte de ferro\nque é o Paraíso Aether flutua no mar?!/Sao os Pokémon que sustentam tudo!\nSabia disso, @?@
178.1 Pois é bom pedir licenca!/Que modo é esse de se dirigir a mim?/De que adianta ter um título se ninguém usa?/Como vao saber o quanto sou importante?@'''.strip().splitlines():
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
