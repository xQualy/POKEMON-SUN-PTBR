from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [358,359,360]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''358.1 A Burnet... bem.../Ela disse que ia ficar triste demais vendo\nvocê partir. Nem quis vir comigo./Sei que é pedir muito, mas dá pra\ndesculpar dessa vez?/Ela pediu pra avisar que o sótao do\nlaboratório continua à sua disposicao.@
358.14 Entao acho que... está na hora de dizer adeus.@
360.3 meu vo=>meu avo'''.strip().splitlines():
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
