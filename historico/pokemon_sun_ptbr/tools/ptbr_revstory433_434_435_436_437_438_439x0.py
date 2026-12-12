from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [433,434,435,436,437,438,439]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''433.2 Já sei! Olhe só! Dá para ver que você\ntem bom senso na hora de treinar Pokémon!
433.3 Quero pedir uma coisa a alguém com\ntanto potencial como você!
433.14 Muito obrigado pela ajuda! Que bom senso!/Com tanta iniciativa, você vai longe!\nQuero só ver o que ainda vai conquistar!
435.1 O que acabei de dar é um Espelho Revelador./Ele muda a forma de Tornadus,\nThundurus e Landorus.@
437.12 Nao desista só porque nao sabe a resposta!\nQue tal dar uma volta no lago?
437.15 Acabou o teste! Foi tao rápido quanto\no estouro de um Balao de Ar!/Talvez nao devesse ter dado alternativas.\nFicou fácil demais!
438.6 Mas quem funga é o nariz, nao os olhos!\nSe estiverem com o nariz escorrendo,~cuide bem deles e limpe o focinho!
439.9 Sim, o Orvalho da Alma.../Se Latios ou Latias segurar este item,\no poder dos golpes dos tipos Psíquico~e Dragao aumentará em 20%.'''.strip().splitlines():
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
