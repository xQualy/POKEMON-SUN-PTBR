from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [140,141,142,143,144]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''140.14 Tem um segredo que faz tanta gente adorar\nesses cogumelos. Vai ter que provar um~pra descobrir qual é!@
144.11 Maravilha! Agora que temos todos os\ningredientes, só precisamos de...@
144.36 Continue apertando [U+E000] para terminar o prato!
140.16 Só falta um ingrediente! Vá lá buscar!@
141.12 Só falta um ingrediente! Vá lá buscar!@
142.14 Só falta um ingrediente! Vá lá buscar!@
143.15 Só falta um ingrediente! Vá lá buscar!@'''.strip().splitlines():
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
