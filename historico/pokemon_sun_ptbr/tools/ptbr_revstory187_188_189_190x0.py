from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [187,188,189,190]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''188.2 Vou ver se algum dos nossos pobres\nPokémon se machucou./E preciso falar com o senhor Faba sobre\no que exatamente houve lá embaixo.@
189.0 Nunca imaginei que um dia fosse ver\numa Ultrafenda de verdade.../Na próxima vez que a gente vir a professora\nBurnet, temos que contar isso pra ela!@'''.strip().splitlines():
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
