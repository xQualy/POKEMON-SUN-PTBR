from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [290,291,292,293,294,295]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''290.4 Mas... quando você levou Null e fugiu\ndo Paraíso Aether, há dois anos...~Você me deixou sozinha com a mamae!~Ela ficou horrível depois que você saiu!/Se eu nao tivesse a Lara ao meu lado...@
290.8 Ilha Poni, lá vamos nós! Bzzt-zzt!/Que novos Pokémon vamos poder abracar\naqui, hein, @?~Ah, se eu tivesse bracos! Bzzzzzzt!@
293.2 Nossa... Admiro muito os Treinadores\nPokémon./Parece um caminho difícil. Vocês têm medo\nde ver seus amigos Pokémon se machucarem,~mas nem isso faz vocês pararem.../Continuam em frente, sempre juntos...@
294.4 Ho ho ho! Sou a vovó da Hapu./Vocês sao amigos da minha menina?
294.10 Querem ir às ruínas da Ilha Poni?\nQue tal uma ajudinha da vovó?~Me dê seu Pager de Montaria um instante.
295.1 Que lugar é este...? Que ar pesado...@'''.strip().splitlines():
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
