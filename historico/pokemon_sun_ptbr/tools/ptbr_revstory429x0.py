from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [429]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''429.3 Desta vez, minha informante foi\nesta jovem esperta aqui!@
429.13 Será que essa jovem tao esperta é forte?@
429.14 Certo! Entao vamos comecar logo!/Hora de a Mina mostrar toda a sua forca!\nVamos liberar o Poder Z!@
429.16 Parece que também nao podemos subestimar\nessa jovem tao esperta...@
429.25 S-sim... Estou bem, senhor Looker./Foi só uma tontura passageira... Estou bem.\nPor favor, nao se preocupe.@
429.28 Mas devo dizer que foi uma sorte e tanto\npoder contar com @.~Que talento para treinar Pokémon.../Eu mal consegui manter aquele Xurkitree\nlonge da cidade...@
429.39 O que foi? Nem um sorriso pra mim?/E eu que vim até aqui só pra falar\nda Ultracriatura que vocês procuram...@'''.strip().splitlines():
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
