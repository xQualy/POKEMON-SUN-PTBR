from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [384]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''8 Hum... Entendi.../Entao os Rockruff encostam as pedras do\npescoco umas nas outras para se cumprimentar?/Nossa. Além de fofinhos, eles sao\nPokémon bem interessantes!
10 ...Hora=>... Hora
11 Ei, você! Você treina Pokémon, nao é?/Aposto que adoraria atender aos desejos\nde uma dama sedutora como eu, nao é?
19 ...Ah=>... Ah
20 ...nao=>... nao
25 ...Desculpe=>... Desculpe
36 ...tao=>... tao
41 Hum... Capturou mesmo!/Quando se fala na regiao de Alola, esse\né um dos primeiros Pokémon que vêm à mente!/Tem algo mais encantador que sua camada\nprotetora e seu ousado mecanismo de defesa?
44 Humm... Desculpe, mas... posso pedir algo?
50 ...me=>... me
91 ...É=>... É
92 M-muito obrigado./É que... foi amor à primeira vista!\nPor um Pokémon chamado Togedemaru!/Adoro esse Pokémon... Tanto que nem tenho\ncoragem de capturar um para mim!/Por isso, queria pedir um favor...\nPode capturar um Togedemaru e me mostrar~o registro na Pokédex para eu poder vê-lo?
96 ...Meu=>... Meu'''.strip().splitlines():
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
 approve(n,fix,'Revisao bilíngue de diálogos e mensagens em contexto, incluindo sentido, voz e concordancia.',category='story_text',ids=range(0,110))
