from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [371]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''93 Que tal colocar na sua equipe qualquer hora?=>Que tal levá-lo na equipe qualquer dia?
96 Que tal colocar na sua equipe qualquer hora?=>Que tal levá-lo na equipe qualquer dia?
106 Que tal convidar=>Que tal convidá-lo
107 Que tal convidar=>Que tal convidá-lo
109 Esse @ selvagem parece ter gostado\ndaqui!~Já está se sentindo em casa./Ele está tao feliz que dá dó de mandá-lo\nembora. Que tal aceitá-lo na equipe?@
119 @ leva jeito para proteger as\nFrutas dos Pokémon do tipo Inseto!@
121 Tentando proteger as Frutas dos Pokémon\ndo tipo Inseto, @ às vezes~acaba baguncando o campo todo!@
123 @ parece gostar de regar os\npés de Frutas!@
124 @ parece gostar de observar as\nFrutas crescendo no campo!@
125 @ sabe espantar os Pokémon do\ntipo Inseto antes que estraguem a colheita!@'''.strip().splitlines():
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
 approve(n,fix,'Revisao bilíngue de diálogos e mensagens em contexto, incluindo sentido, voz e concordancia.',category='story_text',ids=range(68,138))
