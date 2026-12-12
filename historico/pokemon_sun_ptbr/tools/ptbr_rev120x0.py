from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [120]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''25 Acumular eletricidade é da sua natureza.\nQuando nao consegue descarregar toda a\nenergia, às vezes fica estressado.
42 Por vezes, bebem tanto sangue que perdem\na capacidade de voar. Caem no chao e viram\nalimento para outros Pokémon.
47 Espalha esporos tóxicos pelo chapéu do\ncogumelo. Após a colheita, ficam de molho\ne sao fervidos para fazer remédios naturais.
53 É muito convencido, embora menos que\nAlolan Persian. Fazer amizade com este\nPokémon é bem difícil.
60 Ainda nao anda muito bem. Seu Treinador\ndeve praticar com ele todos os dias\npara ensiná-lo a andar.
89 Com a recente melhora no meio ambiente,\neste Pokémon raramente é visto. Há quem\nache que um dia ele pode ser extinto.'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das descricoes da Pokédex em relacao ao original, incluindo habitat, comportamento, formas e medidas.',ids=range(0,95))
