from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [252,253,254,255,256]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''253.11 E quem pediu...?@
255.1 Nao vai sumir desta vez, hein?/Pelo visto, aquelas histórias que ouvimos\nsobre você eram conversa fiada.@
256.2 Eu é que sou o Treinador!/Mas, na hora H, foi a Lílian que teve\nque me proteger.../A Lílian, que nem é Treinadora!@'''.strip().splitlines():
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
