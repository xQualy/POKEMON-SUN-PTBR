from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [307,308,309,310,311]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''308.3 A gente vai fazer vocês falarem,\nnem que doa até os ossos!@
308.4 Tá, doeu até os ossos... Os meus! Ai!@
308.5 Tanto faz! Entao a gente vai pra cima\ncom todos os Pokémon de uma vez, mano!/Vamos dar 200 por cento pra salvar o Guzma!@
308.16 E você, @... É especial mesmo./Enfrentou a Equipe Skull e até encarou\no lado sombrio da Aether./Isso é que é ser Treinador Pokémon.\nNunca vi ninguém como você!@
308.19 tapu=>Tapu
309.11 tapu=>Tapu
309.12 @, usar a Pulseira Z significa que os\nTapu batalham ao nosso lado.@
311.8 Até que foi bom
311.13 Nao se preocupe. Tenho tudo de que preciso!/Trouxe Hiperpocoes, itens Reviver\ne até um monte de Éteres./Só nao sei se trouxe Repelentes Máximos\nsuficientes para um caminho destes...@'''.strip().splitlines():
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
