from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [145,146,147,148,149,150,151,152,153]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''145.6 Sim. No Parque do Vulcao Wela, nem minha\nSalazzle, meu orgulho, teve chance.@
145.8 Pronto! Você concluiu as três provas\nde Akala!/Passou até na minha, que é uma das\nmais difíceis, se quer saber!~Aqui! Um presente pra quem me inspirou tanto!@
146.15 Parece que, na minha prova, você mordeu\nmais do que dava pra mastigar, hein?@
148.7 Salazzle, a Pokémon Totem, é dos tipos\nVenenoso e Fogo. Ela é fraca contra Água./Ela também usa Tormento para impedir que\nseu Pokémon repita o golpe no turno seguinte./Boa sorte. Conto com você.@
151.0 Chegamos à metade! Vamos à terceira danca!@
153.5 E tem mais!/Agora você pode montar em Charizard!/Com a forca de Charizard, você pode voltar\nnum instante a qualquer lugar~que já tenha visitado.@
153.7 capitao=>Capitao'''.strip().splitlines():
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
