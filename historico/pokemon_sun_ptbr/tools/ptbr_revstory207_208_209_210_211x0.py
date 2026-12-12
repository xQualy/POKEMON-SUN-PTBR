from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [207,208,209,210,211]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''207.3 capitao=>Capitao
208.12 Aaaaaai!/Quando você erra, o sistema de seguranca\né ativado e dá um choque!/Eca, sentiu esse cheiro de queimado?!/Tudo bem! Eu aguento! Sou duro na queda!\nSou duro na queda!@
208.22 Sabia que conseguiria, @!/E olha só! Enquanto eu batia papo,\na porta fechou de novo!@
208.27 DESLIGAMENTO DO SISTEMA DE SEGURANCA\nEM 50%./PARA ABRIR A PORTA, RESPONDA AO\nSEGUINTE TESTE DE SONS./DE QUAL POKÉMON É ESTE GRITO?
208.46 T-tudo bem. Sinto uma presenca poderosa.\nNao há dúvida./Está chegando./O Pokémon Totem está a caminho.@
209.0 T-tudo bem. Sinto uma presenca poderosa.\nNao há dúvida./Está chegando./O Pokémon Totem está a caminho.@'''.strip().splitlines():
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
