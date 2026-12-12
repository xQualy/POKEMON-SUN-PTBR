from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [66,67,68,69,70]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''66.0 E ai,=>E aí,
66.14 capitao=>Capitao
66.16 isso ai=>isso aí
66.18 Que dó de @! Deixe que eu cuide\ndisso, está bem?@
67.6 Sabe, batalhar aproxima os Treinadores./Mas o quanto você precisa se aproximar\npra receber um desafio depende do tipo~de Treinador que encontrar!
67.8 Que dó de @! Deixe que eu cuide\ndisso, está bem?@
67.10 Vou te ensinar as táticas que aprendi na\nescola... vencendo você com elas!
67.18 Ai, já era.=>Aí já era.
69.0 capitao=>Capitao
69.2 @ acabou de se mudar da\nregiao de Kanto pra cá, pra Alola./@EleEla leva jeito pra usar os golpes. Acho\nque @eleela vai longe nas batalhas, viu?@
69.4 capitaes=>Capitaes
69.5 capitao=>Capitao
69.6 cidade de=>Cidade de'''.strip().splitlines():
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
