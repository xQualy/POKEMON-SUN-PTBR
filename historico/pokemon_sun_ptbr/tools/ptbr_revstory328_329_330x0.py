from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [328,329,330]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''328.0 entre Nihilego e eu=>entre Nihilego e mim
328.1 Mas vocês...!/Por que insistem em me importunar?!\nEstou farta de vocês. Completamente farta!/Quem deixou vocês entrarem neste mundo\nlindo e perfeito que divido com minhas criaturas?@
328.7 Aqui posso viver num mundo onde só\nexiste aquilo que amo!/E é aqui que vou viver!@
328.20 Terrível? Eu?/O que me distingue de um Treinador Pokémon\ncomo essa sua “companhia” aí?/Quando um Pokémon nao serve mais, o que\nvocê faz? Tira da equipe quando bem quer.@
328.23 Seu Treinadorzinho detestável!=>Como eu detesto você!'''.strip().splitlines():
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
