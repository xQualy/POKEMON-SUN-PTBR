from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [131,132,133,134]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''131.1 Eu... confesso que estou dividida./É frustrante ver a derrota de todos os\nWishiwashi que treinei com tanto empenho.../Mas você passou na minha prova, @.\nNao posso deixar de comemorar!@
131.4 vara de pesca=>Vara de Pesca
131.5 É assim que se usa minha vara de pesca:=>Vou ensinar a usar minha Vara de Pesca.
131.12 Otimo.=>Perfeito.
133.1 Você ai=>Você aí
133.8 isso ai=>isso aí
133.11 por ai=>por aí
133.15 Com tanta derrota, os chefes vao se irritar!/A culpa é sua, pode acreditar!\nMeu choro tá salgado que nem o mar!@'''.strip().splitlines():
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
