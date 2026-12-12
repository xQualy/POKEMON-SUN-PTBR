from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [268,269,270,271]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''268.1 Descobrimos umas coisas sobre Cosmog!/Parece que ele pode ser uma Ultracriatura\ne, sob estresse extremo, cria Ultrafendas!~Será que é pra fugir ou algo assim?@
268.2 Sob estresse.../Quer dizer, se alguém o machucar?/Foi por isso que ela fugiu com ele?@
269.6 Agora que conhecem o lado sombrio\ndo Paraíso Aether, seria muito~conveniente que vocês três sumissem!
269.10 Ufa! Valeu, @ e @!/Quando a gente tem que vencer de qualquer\njeito, nao dá pra hesitar nem um pouco, né...@
270.8 É, ela é muito gentil... desde que você\nnao signifique nada pra ela.@
271.1 Mas eu sabia que seguiriam em frente.\nPrevi cada passo de vocês./Sabia que tentariam chegar à presidente.@'''.strip().splitlines():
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
