from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [191,192,193,194,195]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''191.9 Por que será que ele marcou num jardim?\nA gente descobre quando chegar lá, né?@
191.10 Pokédex de ilha=>Pokédex de Ilha
192.2 E ai=>E aí
192.9 Podem ir sem mim, professor./Tenho um encontro pra lá de especial\ncom uma loja de malasadas!/Visitar cada uma delas é o meu próprio\ndesafio das ilhas, né?@
193.13 cidade=>Cidade
194.1 Ai vi=>Aí vi
194.3 Mas a moca da loja me explicou como\nchegar à biblioteca!~No fim, foi até bom./...Se bem que era só seguir em frente.\nA biblioteca fica logo depois da loja.@
194.7 tapu=>Tapu
194.12 tapu=>Tapu
195.0 O livro que procuro é muito antigo./Ele reúne aqueles mitos e lendas de que\na professora Burnet me falou...@'''.strip().splitlines():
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
