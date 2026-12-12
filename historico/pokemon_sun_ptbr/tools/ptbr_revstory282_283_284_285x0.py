from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [282,283,284,285]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''282.2 Dona presidente... O experimento deu\ncerto, hein?/Bora pegar essa Ultracriatura sinistra e\ndar uma surra nesses pirralhos folgados!@
282.6 Meu parceiro Null nasceu para eliminar\nUltracriaturas!@
282.8 criaturas=>Ultracriaturas
284.11 Peguei Nebby e fugi com ele, mas fugir\nnao mudou nada.../Desta vez, tenho que encarar minha mae\nde frente e dizer o que penso!@
284.16 É, estou acabado!@
285.0 @?/Quando quiser ir vê-la, a senhorita\nLílian está esperando lá fora...@'''.strip().splitlines():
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
