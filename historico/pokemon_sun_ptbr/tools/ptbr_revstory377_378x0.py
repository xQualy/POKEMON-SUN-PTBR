from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [377,378]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''377.0 Quem é você, @mocomoca?\nVocê conhece a mana?
377.6 O quê?
377.25 Quem é mais forte? Você ou quem veio\nte visitar? Tipo, se você lutar A SÉRIO?
377.28 Bem... Nao sei ao certo. Quanto a @,\nsei que @eleela é muito forte.@
378.28 Ué? O que foi?/É alguma coisa sobre meu irmao?@'''.strip().splitlines():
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
