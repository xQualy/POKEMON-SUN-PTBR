from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [444,445,446]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''445.8 Ah, Capitao Ilima! Que bom que veio.\nPrecisa da ajuda da polícia de Hau’oli?
445.27 Passo o dia procurando criancas e Pokémon\nperdidos e orientando turistas sem rumo./Só o que nunca se perde em Alola é a paz!\nHoje nao foi diferente!
446.34 Você viu que tinha pela frente alguém\nmais forte que você e até que eu.../e, mesmo assim, você e Grimer enfrentaram\n@eleela com tudo o que tinham./É isso que sempre quis ver em você!\nEssa persistência, essa determinacao!/É por isso que você e Grimer...\nÉ por isso que vao assumir meu lugar.
446.36 Desculpe usar você pra dar uma licao nele./Quando vi seu amuleto do desafio das ilhas,\ntive essa ideia, sabe?/Aceite isto pela ajuda. Pode até ter\numa torcao, mas nao é lixo!'''.strip().splitlines():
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
 for i,r in enumerate(rs):
  if 0<=i<=9999 and r['status']=='translated':
   before=fix.get(i,r['target'])
   after=re.sub(r'(?<=\w\.\.\.)(?=[A-Za-zÀ-ü])',' ',before).replace('Pokébola','Poké Bola').replace('At. Esp.', 'Atq. Esp.')
   if before!=after:fix[i]=after
 approve(n,fix,'Revisao bilíngue de diálogos e mensagens em contexto, incluindo sentido, voz e concordancia.',category='story_text',ids=range(0,10000))
