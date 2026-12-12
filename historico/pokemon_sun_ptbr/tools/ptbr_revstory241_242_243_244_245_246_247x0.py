from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [241,242,243,244,245,246,247]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''241.7 Ah... Quando a gente nao pode se dar ao\nluxo de perder, batalhar perde a graca...@
242.6 Sem minha Pokémon, fico aqui sem ninguém\ne morrendo de medo... Nem durmo sem ela...
243.1 Bem, que seja. Eu topo jogar com você.\nAssim lhe faco companhia./O tio Grimsley vai jogar uma moeda.\nQual é seu palpite? Cara ou coroa?@
243.5 ...Impressionante. Foi um palpite ou será\nque você prevê o futuro?/Neste momento, você e seus Pokémon\nbrilham intensamente.@
243.9 Talvez você já saiba, mas vou dizer\nmesmo assim./Ao montar em Sharpedo, aperte [U+E001] para\nusar o @Jato@ e quebrar rochas~como aquelas ali.@
246.0 E ai=>E aí
247.0 Você aí, garoto.
247.1 Você aí, garota.'''.strip().splitlines():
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
