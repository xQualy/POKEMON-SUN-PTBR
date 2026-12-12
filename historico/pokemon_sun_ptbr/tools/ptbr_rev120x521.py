from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [120]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''553 Agarra a presa com as poderosas mandíbulas\ne gira o corpo para parti-la ao meio.
662 Nao tolera que outros Fletchinder entrem\nem seu território, que tem várias milhas\nde raio.
663 Voa direto para a presa a quase 310 milhas\npor hora, espalhando brasas pelas frestas\nentre as penas.
706 Por ser dócil, é alvo de provocacoes. Quem\no provoca sente a forca dos chifres e leva\nboas pancadas de sua cauda grossa.
730 Seu canto é a principal arma em batalha.\nA prioridade do Treinador é cuidar da\ngarganta deste Pokémon todos os dias.
736 Costumam se reunir em locais frequentados por\nPokémon elétricos para evitar ataques\nde Pokémon pássaros.
738 Produz eletricidade com um órgao no\nabdome. Domina os Pokémon pássaros\ncom poderosos raios de energia elétrica.
739 De tanto dar socos, suas pincas se soltam,\nmas logo crescem de novo. A pouca carne\nque contêm tem um sabor intenso e delicioso.'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das descricoes da Pokédex em relacao ao original, incluindo habitat, comportamento, formas e medidas.',ids=range(521,741))
