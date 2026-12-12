from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [71,72,73,74,75,76,77,78,79]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''71.7 E agora, aonde vocês vao?@
71.8 cidade=>Cidade
71.12 Ah, Hau.../É melhor irmos atrás dele antes que\nvá longe demais, @./Hau’oli é a maior cidade de toda Alola.@
71.14 E ai,=>E aí,
72.3 Espero que você se aproxime de muita\ngente nova!
75.1 E ai,=>E aí,
75.3 Ei, @! Entra aqui comigo.\nJá sei de uma coisa legal pra você fazer!@
79.0 @, Hau... Vocês passaram no\nPosto de Turismo? Como foi?@
79.4 Hein?@'''.strip().splitlines():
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
