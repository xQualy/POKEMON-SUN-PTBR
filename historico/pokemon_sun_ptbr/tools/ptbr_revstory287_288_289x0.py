from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [287,288,289]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''287.18 Resolver essa confusao. Preciso colocar\no Paraíso Aether em ordem.@
288.8 E eu nem fiz a prova da Acerola ainda.\nTenho que recuperar o tempo perdido!@
288.12 Fiquei muito feliz por você também ter\nvindo, Hau.@
288.15 Acho que é hora de desejar boa viagem, né?/Até a gente se ver de novo, @,\nminha equipe e eu vamos treinar pra valer!/Prepare-se pra surpresa da sua vida!@'''.strip().splitlines():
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
