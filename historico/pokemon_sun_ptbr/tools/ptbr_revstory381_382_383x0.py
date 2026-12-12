from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [381,382,383]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''381.19 @, deixe esse jovem teimoso comigo./Ainda vou fazer dele um grande Treinador.\nDou minha palavra de kahuna!/Espero que isso sirva de penitência pelos\nerros dele e da Equipe Skull.@
381.23 Nem pense que vou pedir seu perdao!\nIsso aqui nao é um pedido de desculpas!/Mas cala a boca e pega isso! Ganhei\nna minha primeira vitória e sempre foi~meu amuleto da sorte!@
382.10 Hum? É difícil saber se você cuidou\nbem de um Ovo, sabe?
382.25 Poucas vezes vi tanto carinho entre amigos!\nAcho que fiquei com inveja!
383.3 Ah! Olá. Prazer em conhecer você.\nSou Carvalho, Samson Carvalho./Sou pesquisador Pokémon e estudo as\nvariantes regionais encontradas por aqui.@'''.strip().splitlines():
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
