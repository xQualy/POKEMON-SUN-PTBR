from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [121,122,123,124,125]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''121.2 Levo! Muito a sério! É sério, nunca me\ndiverti tanto!@
121.16 Preciso enfrentar adversários cada vez\nmais fortes. Ainda nao estou pronto...@
121.22 Pera ai=>Pera aí
121.24 Era de se esperar que um moleque sem teto\ntambém fosse um covarde, né?/Relaxa! A gente tem coragem de sobra\npra dar e vender!@
121.26 Hein?@
121.30 Bora embora! Os Murkrow já estao gritando,\ne a gente vai saindo de fininho... voando!@
121.35 Nada de sumo de Alola! Nao, senhor!\nQuem disse que quero imitar o kahuna Hala?
122.0 Olá. Meu nome é Lana./Sou a Capita da Colina Brooklet.@
123.2 Já que tem coragem de enfrentar as provas,\npeco que investigue aquela agitacao~e descubra o que a está causando./Claro que nao vou pedir que nade até lá.\nTenho um belo presente para você.@
124.0 Estou transbordando de curiosidade.../Por isso, agradeceria se investigasse\naqueles respingos na água.@
124.4 Nossa, o que é aquilo?/Ouco a água se agitando ali adiante...\nParece que agora as ondas sao maiores!@
125.3 O que quer que esteja levantando essa\nlinda cortina de água deve ser enorme.../Um jovem Nadador bem forte, talvez?\nOu um magnífico exemplar de Pokémon?@'''.strip().splitlines():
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
