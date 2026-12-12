from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [200,201,202,203]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''200.2 Relaxa, você vai chegar lá com vida!\nNao sou nenhum Exeggutor! He, he...
201.7 E pensar que um dia a garotada de Alola\npoderá ir do título do desafio das ilhas~até o título mundial!/E, quando tivermos nosso Campeao, ele vai\nmostrar ao mundo o que os Pokémon~de Alola e seus Treinadores~têm de tao especial!@
203.0 E aí!@
203.2 capitao=>Capitao
203.3 capitao=>Capitao
203.4 capitao=>Capitao
203.10 E outra, parceiro, meu nome é Kukui!\nQuem é esse tal de Royal Mascarado?!@'''.strip().splitlines():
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
