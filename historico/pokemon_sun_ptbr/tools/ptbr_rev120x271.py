from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [120]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''283 Ao sentir perigo, libera um líquido doce\npelo alto da cabeca. Os Pokémon pássaros\ndetestam o gosto desse líquido.
296 Todos os dias treinam juntos logo cedo.\nDurante a tarde, comem e tiram uma soneca.\nDepois, voltam a treinar.
410 Vivia nas selvas primitivas. Acredita-se\nque poucos inimigos ousassem encarar\num rosto tao bem protegido.
478 Surgiu quando a alma de uma mulher perdida\nnuma montanha nevada possuiu uma estalactite\nde gelo. Seu prato favorito é a alma de homens.
508 É tao sensato que ninguém teme que ataque\nas pessoas. Alguns pais até confiam a ele\na tarefa de cuidar dos filhos.'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das descricoes da Pokédex em relacao ao original, incluindo habitat, comportamento, formas e medidas.',ids=range(271,521))
