from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [106,107,108,109,110]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''106.5 E ai,=>E aí,
107.0 Quero ver em que golpes você e seus\nPokémon vao colocar toda a alma...~agora que concluiu sua primeira prova,~@!@
108.16 O selo=>O carimbo
108.17 A lua de dia... O sol à noite.../Agora veremos se você consegue se dedicar\nde coracao a algo que os olhos nao veem,~mas que é muito real./Ao seguir no desafio das ilhas, pense no\nque faz de cada pessoa e cada Pokémon~que encontrar aquilo que sao, tanto no~que se vê quanto no que nao se vê./Sei que um dia verá Tapu Koko de novo.@
109.1 Calma ai=>Calma aí
109.8 por ai=>por aí
109.9 Vou explicar o equipamento que lhe dei.../O Pager de Montaria serve para chamar\num Pokémon de Montaria./Segundo o manual, “Aperte o @Botao Y@\npara ligar o Pager de Montaria!~Use o Botao B para correr!”@
109.12 de montaria=>de Montaria'''.strip().splitlines():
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
