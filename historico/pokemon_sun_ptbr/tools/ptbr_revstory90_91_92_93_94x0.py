from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [90,91,92,93,94]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''90.3 É bom ter Reviver na Bolsa! Se um Pokémon\ndesmaiar na batalha e nao puder continuar,~um Reviver já poe ele de pé!/Mas acho que aqui nao tem Reviver. Sabia\nque os PokéMercados às vezes vendem~coisas diferentes? E tem mais!/Até os dois vendedores do mesmo balcao\noferecem produtos diferentes!@
90.4 Vou passar na cafeteria pra tomar algo\ngostoso e ganhar animo pra primeira prova!@
90.5 Caxi=>Caxí
91.0 capitao=>Capitao
92.0 capitao=>Capitao
92.8 Muitos Pokémon fortes moram aqui, mas\nhá um que se destaca por ser mais forte~e temível que todos os outros.~É o chamado @Pokémon Totem@!/Ele será o maior obstáculo no seu caminho\npara concluir minha prova!@
92.11 capitao=>Capitao
93.4 Só tentar a prova já é difícil. E você foi\naté o fim e conseguiu o Cristal Z!~Vou ficar de olho na sua carreira!
94.17 Ei, será que essas tocas sao todas ligadas?/Se forem, é só plantar a ossada aqui\nque ninguém sai desses buracos, né?@
94.20 Ah, cansei! Vou nessa!@'''.strip().splitlines():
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
