from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [399,400,401,402,403]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''399.10 ...Era=>... Era
399.12 ...Nao=>... Nao
399.16 Ataque Esp.=>Atq. Esp.
399.17 Defesa Esp.=>Def. Esp.
399.19 Seu primeiro Pokémon tem Natureza @.\nOs atributos dele crescem por igual./Por mim, tanto faz. É tudo igual!
399.25 Você também manda muito bem!\nAfinal, conseguiu me vencer.~Pode se gabar, se quiser./Vou até curar seus Pokémon, já que\nteve coragem de me enfrentar.
399.39 ...É=>... É
400.5 ...de=>... de
401.0 Ovotimo! Já que está aqui,\ndeixe eu mostrar uma coisa!
402.12 ...Tudo=>... Tudo
403.4 ...Entao=>... Entao
403.7 ...Entao=>... Entao'''.strip().splitlines():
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
