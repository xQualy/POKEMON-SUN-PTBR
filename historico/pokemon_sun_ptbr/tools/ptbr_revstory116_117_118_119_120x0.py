from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [116,117,118,119,120]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''116.13 pedra cintilante=>Pedra Cintilante
117.0 Pare ai=>Pare aí
117.16 O item que acabei de entregar a você serve\npara coletar Núcleos e Células de Zygarde./Depois explico melhor. Por enquanto,\nguarde-o com cuidado./Que tal treinar seus Pokémon na Rota 4\npara o desafio das ilhas?/Vamos indo! Boa viagem!@
118.6 Sabe, nas batalhas Pokémon, às vezes a\ngente ganha, às vezes perde./Mas só perde de verdade quem nao se\ndiverte na batalha, né?/Bom, vou indo pro Rancho Paniola!@
119.1 A Capita está aqui agora. Venha!
120.1 A Capita está aqui agora. Venha!
120.6 Stoutland consegue farejar itens\nenterrados no chao, até aqueles que~você nem consegue ver!/O segredo é montar nele e apertar o\nBotao B para usar a @Busca@~de Stoutland!/Suba e experimente! Tem um monte de\ncoisas por aí pra você encontrar!@'''.strip().splitlines():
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
