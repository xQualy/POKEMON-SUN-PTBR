from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [352,353,354,355,356,357]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''352.3 Acho que, se pudesse vir, até minha mae\nia sorrir e dar risada ao ver tudo isso...@
352.10 meu vo=>meu avo
352.13 Foi mal! Quis dizer... Campeao!@
355.1 Foi a campainha?/Ah, deve ser o Kukui. Abra a porta pra\nele, @, por favor.@
356.5 meu vo=>meu avo
356.21 bem no fundo=>lá no fim'''.strip().splitlines():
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
