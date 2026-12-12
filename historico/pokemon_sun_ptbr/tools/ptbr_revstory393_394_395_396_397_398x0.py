from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [393,394,395,396,397,398]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''393.1 Mais escuro que Darkrai, que desespero! ♪\nVi um Fearow? Tremo por inteiro! ♪/Sem ninguém por perto, bate a solidao, ♪\nmas na Cidade de Po mantenho a posicao! ♪/Ei, manda o giro, Spinda!@
396.11 Olivia, a dona da loja, trouxe esta raridade\nde Sinnoh para ajudar a divulgar~os Pokémon Fósseis./É um Fóssil do resistente Pokémon Cabecada,\nque atacava com a cabeca dura./É muito precioso, entao cuide bem dele.
396.13 Olivia, a dona da loja, trouxe esta raridade\nde Unova para ajudar a divulgar~os Pokémon Fósseis./É um Fóssil do Pokémon Primeira Ave,\npossível ancestral dos Pokémon Ave./Nao dá para encontrá-lo aqui em Alola.\nCuide muito bem dele.
396.14 Olivia, a dona da loja, trouxe esta raridade\nde Sinnoh para ajudar a divulgar~os Pokémon Fósseis./É um Fóssil do resistente Pokémon Escudo,\nque se protegia com a cabeca dura./É muito precioso, entao cuide bem dele.
397.14 Foi... um acidente./Na hora da batida, meu marido chamou\nMachamp de volta para a Poké Bola.~Foi um milagre Machamp ter sobrevivido.~Mas meu marido.../Desde o acidente, Machamp nao suporta\nficar dentro de uma Poké Bola.~Ele até jogou a própria Poké Bola longe.
398.0 ...tem=>... tem'''.strip().splitlines():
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
