from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [119]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''546 Ao encontrar outros da espécie, gruda neles.\nQuando muitos se juntam, parecem uma\nnuvem de tempestade do tipo cúmulo-nimbo.
552 Deslocam-se em pequenos grupos. Em geral,\numa fêmea lidera o grupo e os machos\nbuscam alimento.
564 Estudos de sua estrutura óssea indicam\nque pode mergulhar a mais de meia milha\nde profundidade no oceano.
566 Ancestral de todos os Pokémon pássaros,\nArchen nao sabia voar. Saltava da copa\nde uma árvore para a de outra.
582 Este Pokémon nasceu de uma estalactite\nde gelo. Com o hálito gelado, cria cristais\nde gelo e faz nevar.
724 Dispara penas em forma de flecha das asas\ncom tanta precisao que pode perfurar uma\npedrinha a mais de cem jardas de distancia.
733 Em batalha, seu bico esquenta e passa\nfacilmente dos 212 °F. Uma bicada pode\ncausar queimaduras graves.
752 Ataca com a bolha de água que cobre sua\ncabeca, dando cabecadas. Pokémon pequenos\nsao sugados pela bolha e se afogam.
762 As sépalas da cabeca se desenvolveram para\nproteger o corpo. Sao tao duras que nem as\nbicadas de Pokémon pássaros lhe fazem mal.'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das descricoes da Pokédex em relacao ao original, incluindo habitat, comportamento, formas e medidas.',ids=range(541,791))
