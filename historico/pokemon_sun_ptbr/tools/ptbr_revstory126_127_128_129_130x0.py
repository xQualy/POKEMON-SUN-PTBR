from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [126,127,128,129,130]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''126.0 nadador=>Nadador
126.3 nadador=>Nadador
127.5 Mas estamos perto do mar./Se esse barulho vem do mar... o que será\nque está agitando tanto a água?/E agora comecou a chover. A chuva aumenta\na potência dos golpes do tipo Água~em metade do valor original.../Será que é obra de algum Pokémon cujos\ngolpes ficam ainda mais fortes~com a chuva?@
128.2 capita=>Capita
128.5 Lembre-se de que só poderá capturar\nPokémon aqui após concluir minha prova./Entao, que comece a prova!@'''.strip().splitlines():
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
