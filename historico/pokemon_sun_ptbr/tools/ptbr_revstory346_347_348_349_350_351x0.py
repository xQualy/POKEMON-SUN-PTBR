from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [346,347,348,349,350,351]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''346.6 Agora todos vao disputar seu lugar.\nPrepare-se para enfrentar novos rivais!@
347.4 N-nao foi nada fácil... Mas estou muito\nfeliz por ter vindo a Alola!@
347.6 Ei, @.../A festa ainda vai durar um bom tempo,\nnao acha?/Será que... a gente podia sair de fininho\npra visitar as Ruínas do Conflito?/O kahuna Hala disse que já consertaram\na ponte.@
351.0 pode se tornar=>conseguiu se tornar
351.1 pode se tornar=>conseguiu se tornar
351.18 Mas fico tao feliz por termos vindo aqui!\nEra um peso que eu trazia no coracao...@'''.strip().splitlines():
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
