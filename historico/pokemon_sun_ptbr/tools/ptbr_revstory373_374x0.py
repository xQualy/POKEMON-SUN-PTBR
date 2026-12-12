from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [373,374]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''373.3 Aqui param as balsas da\nVila do Povo do Mar.
374.0 Uma delícia que nasceu em Alola!\nBoas-vindas à Loja de Malasadas do bairro!
374.3 Que tipo de malasada você quer hoje?
374.11 Até a próxima! Lembre-se do nosso lema!\nMALASADA! Mais Alegria a Cada Mordida!
374.12 Que tal se sentar? Vou trazer uma\nmalasada que acabou de sair da frigideira!
374.16 Obrigado pela compra!/A Malasada Grande é enorme!\nDivida a sua com seus Pokémon!'''.strip().splitlines():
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
