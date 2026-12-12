from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [154,155,156,157,158]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''154.0 Você ai=>Você aí
154.1 Ah, com licenca! Sou cientista e me\nchamo Colress./Minha pesquisa trata de como despertar\no potencial dos Pokémon./O que desperta o poder dos Pokémon é...@
154.11 Se dominar o Ataque de Chamas, poderá\ntravar uma bela batalha contra o Totem~da próxima prova... a da Selva Lush.@
155.1 Soube que concluiu a prova da Mallow, hein?\nEntao tenho um presente pra você!/Essa MT ensina Golpe Certeiro.\nÉ um golpe que nunca erra!@
156.0 E ai=>E aí
157.0 E ai=>E aí
157.1 Acabei de passar na prova da Mallow, sabia?/Ufa! Aquele Especial de Mallow era de\narrebentar a boca de tao bom, né?@
158.4 nem pensei em me tornar uma.=>nem quis ser Treinadora.'''.strip().splitlines():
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
