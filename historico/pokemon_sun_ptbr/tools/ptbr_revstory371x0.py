from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [371]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''18 Você nao tem Pokéfeijoes Comuns suficientes./O certo é colocar sete Pokéfeijoes Comuns\nna garrafa antes de soltá-la no mar!/Que tal procurar alguns na Ilha dos Feijoes?@
23 Nao é bom plantar Frutas sem Pokémon\npor perto para cuidar delas!/Capture mais Pokémon e coloque-os nas\nCaixas, @meu garotominha garota!@
37 Certo! Tudo pronto!/Seus Pokémon vao adorar! Vao brincar,\nficar mais fortes e se divertir pra valer!@
55 Vai dar uma boa motivacao!=>Isso vai dar um animo e tanto!
56 Vai dar uma boa motivacao!=>Isso vai dar um animo e tanto!'''.strip().splitlines():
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
 approve(n,fix,'Revisao bilíngue de diálogos e mensagens em contexto, incluindo sentido, voz e concordancia.',category='story_text',ids=range(0,68))
