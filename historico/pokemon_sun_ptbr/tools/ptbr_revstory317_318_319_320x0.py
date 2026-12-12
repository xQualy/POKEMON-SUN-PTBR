from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [317,318,319,320]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''317.1 capita=>Capita
317.2 por ai=>por aí
317.7 capita=>Capita
318.8 Sabe... os pais sao pessoas como nós.\nE os filhos também./Pais e filhos deveriam poder conversar\nsobre o que sentem.@
319.5 Ela vai ter que me ouvir...\nVou dizer o que sinto!~Mesmo sem ser Treinadora, posso fazer isso!@'''.strip().splitlines():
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
