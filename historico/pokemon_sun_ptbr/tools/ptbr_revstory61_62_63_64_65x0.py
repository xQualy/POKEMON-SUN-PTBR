from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [61,62,63,64,65]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''61.2 O Rockruff mandou bem demais nos golpes!\nMinha pesquisa rendeu pra valer./Ei, @, me empresta sua\nPokédex por um segundo?@
61.5 O que chegou...?@
61.20 Pelo que to vendo=>Pelo que vejo
61.23 @ chegou a Alola faz pouco tempo./Por isso resolvi dar esta Rotom Dex a\n@eleela. Assim @eleela pode se orientar melhor!@
62.27 Por mim, tudo bem! Só quero brincar com\nmeus Pokémon! Quer dizer, treinar! Isso!@
62.29 E você já se deu tao bem com @\ne com Rotom, mesmo tendo acabado~de conhecê-los.../Até Nebby gosta de você! Acho que tem\nalgo em você que deixa os Pokémon~à vontade ao seu lado.@
64.3 E no PokéMercado você pode comprar itens\nde todo tipo pra ajudar nas provas./No seu lugar, eu daria uma olhada.@
64.4 Ali fica a cafeteria.@
64.5 De vez em quando, gosto de relaxar ali com\num copo de Leite Moomoo bem gelado.@'''.strip().splitlines():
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
