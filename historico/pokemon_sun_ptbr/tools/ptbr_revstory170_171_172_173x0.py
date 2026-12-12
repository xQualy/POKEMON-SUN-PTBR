from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [170,171,172,173]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''171.9 E esta pessoa é=>E aqui está
171.11 @... Obrigada por tirar um tempo\npra conhecer o povo e os Pokémon de Alola.@
172.0 capitaes=>Capitaes
172.4 Perfeito! Vamos dar tudo de nós!/Meus parceiros sao todos do tipo Pedra.\nSao uma gracinha, mas sao duros na queda!@
173.3 continuo visitando,=>sempre volto aqui,
173.5 próprios tapu=>próprios Tapu'''.strip().splitlines():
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
