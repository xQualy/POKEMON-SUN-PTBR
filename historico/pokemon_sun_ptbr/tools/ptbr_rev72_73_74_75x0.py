from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [72,73,74,75]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''72.2 Você já atingiu o limite de fotos!\nBora escolher uma, zzt-zzt...
73.70 Você ainda nao escolheu o Pokémon\nque precisa participar.
74.25 Atq. Esp.
75.11 Remédio\nCura problemas de estado
75.18 Os Pokémon podem se sujar nas batalhas.\nUse os utensílios de higiene para limpá-los!\nTambém dá para curar problemas de estado,\ncomo envenenamento ou paralisia.
75.39 Sorria um pouco mais!'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao contextual bilíngue de menus, mensagens e comandos de interface.',ids=range(0,10000))
