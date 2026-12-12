from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [5]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''0 Boas-vindas à Cafeteria do Centro Pokémon!\nO relógio aqui em Alola marca @ h./Aqui na cafeteria, oferecemos aos clientes\num momento de sossego.
12 Saboreie a harmonia entre o doce e o azedo\nque só a Fruta Caxí cultivada sob o sol~de Alola pode oferecer.
19 Saboreie este chá suave. Para prepará-lo,\nfermentamos as folhas de que Roserade~mais gosta.
23 os tapu=>os Tapu
36 Este Cacau Tapu é a especialidade da casa./Aliás, sabia que a palavra inglesa “taboo”\npode ter surgido aqui mesmo em Alola?/Mas, pra falar a verdade, me dá preguica\nde conferir se é verdade ou nao.
51 Pokémon de Planta e Elétricos sao muito\nbons no ataque contra os do tipo Água.=>Golpes dos tipos Planta e Elétrico sao\nmuito eficazes contra Pokémon do tipo Água.
52 Pokémon de Planta e Elétricos sao muito\nbons no ataque contra os do tipo Água.=>Golpes dos tipos Planta e Elétrico sao\nmuito eficazes contra Pokémon do tipo Água.
53 Pokémon de Planta e Elétricos sao muito\nbons no ataque contra os do tipo Água.=>Golpes dos tipos Planta e Elétrico sao\nmuito eficazes contra Pokémon do tipo Água.
71 As vezes dá=>Tem hora que dá
76 A propósito, você tem montado em Stoutland?/Com a ajuda desse Pokémon, dá pra achar\ntodo tipo de coisa pelo caminho./Quando monto em Stoutland, me empolgo\ntanto que até perco a nocao do tempo.
91 passar um tempinho em companhia.=>passar um tempinho juntos.
92 As vezes a batalha=>Tem hora que a batalha'''.strip().splitlines():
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
