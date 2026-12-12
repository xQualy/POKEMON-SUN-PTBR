from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [100,101,102,103,104,105]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''101.8 Em cada local de prova dos Capitaes,\nvocê encontrará um Pokémon muito forte,~como o @ que acabou de enfrentar.@
101.9 Esses Pokémon podem @chamar aliados@\npara reforcar seu ataque em batalha./É uma tática rara em outras regioes./Será que os Pokémon de Alola gostam mais\nde ajudar uns aos outros?@
102.0 capitao=>Capitao
102.1 capitaes=>Capitaes
102.3 capitao=>Capitao
102.5 capitao=>Capitao
103.0 E ai,=>E aí,
103.8 Ah, entao é por isso que anda com essa\ncara de cansado, professor?@
103.9 Nao! Parece que me acertaram com Amnésia!/Esqueci que perdi a Lílian de vista na Rota 3!/Será que tem um tempinho pra me ajudar\na procurar a Lílian, @?@
103.11 Valeu, parceiro! Vamos nos dividir pra\nachar a Lílian, beleza?@
104.11 aparencia=>aparência'''.strip().splitlines():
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
