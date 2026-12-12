from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [458,459,460,461,462,463,464,465]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''459.12 Hum.../Talvez seja hora de eu também conhecer\num pouco mais do mundo.../E acho que vou comecar pela Liga Pokémon./Ouvi dizer que quem ganhou o título de\nAlola é forte pra valer.@
460.5 Mas a senhorita Lílian encontrou esperanca\nnum livro que leu há muito tempo.@
464.9 Com uma Pedra-Chave, você pode fazer\num Pokémon que segura uma Megapedra~megaevoluir!@
465.1 Viu só, Red? Ainda levo jeito!@
465.6 Prazer em conhecer você. E parabéns por\nconquistar o título da Liga de Alola!@
465.8 É bom conhecer mais alguém que já\nvenceu a Liga, né? O que acha, Red?@
465.20 Fomos chamados para ser os novos\nchefes da Árvore de Batalha!@'''.strip().splitlines():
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
