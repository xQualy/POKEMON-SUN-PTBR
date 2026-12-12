from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [135,136,137,138,139]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''135.3 Vim mostrar pra todo mundo a maravilha\nque é a Batalha Real! Isso aí!~Me chamam de... Royal Mascarado! Uhu!
135.10 Isso ai=>Isso aí
135.14 Você ai=>Você aí
135.15 isso ai=>isso aí
136.0 E ai=>E aí
136.8 Sou Kiawe, o Capitao do tipo Fogo./A Rota 7 leva ao Parque do Vulcao Wela.\nEstarei esperando no pico./Se pretende levar o desafio das ilhas\naté o fim, suba até o topo~com sua equipe mais forte!@
137.3 Bom, eu estou me divertindo pra valer!@
138.0 capitao=>Capitao
138.2 capita=>Capita
139.5 Isso! Só pode ser!/Vou preparar minha especialidade,\no Especial de Mallow!@
139.14 Nao esqueca de pedir uma patinha\na ajuda de Stoutland durante a prova!=>Durante a prova, peca uma maozinha...\nou melhor, uma patinha ao Stoutland!'''.strip().splitlines():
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
