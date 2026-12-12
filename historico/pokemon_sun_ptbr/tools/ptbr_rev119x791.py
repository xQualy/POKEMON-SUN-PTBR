from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [119]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''793 Uma das misteriosas Ultracriaturas.\nHá relatos de que as pessoas parasitadas\npor ela ficam violentas de repente.
822 O ar que exala tem temperatura inferior a\n-58 °F. Os idosos de Alola ainda chamam\neste Pokémon pelo nome antigo, Keokeo.
826 Este Pokémon astuto e orgulhoso veio de\nfora de Alola. Por acao humana, a espécie\nse multiplicou e voltou à vida selvagem.
832 Toda a energia da Megaevolucao foi para\nShellder, que estava na cauda de Slowpoke\ne acabou por engoli-lo inteiro.
835 Gengar se relaciona de um jeito perverso.\nSó se interessa por adversários que\nconsidera presas.
891 Castform assume esta forma quando fica\ncoberto de neve. Seu corpo parece feito\nde gelo e tem temperatura próxima de 23 °F.
910 Shellos vive no mar e se farta de plancton.\nQuanto mais belo o oceano onde mora,\nmais intensa é sua cor.
1016 Zygarde assume esta forma para dominar,\ncom seu imenso poder, aqueles que\ncolocam o ecossistema em risco.
1058 Depois de tanto trabalho com o disfarce,\no pescoco quebrou. O que está lá dentro\ndeve estar ileso, mas ainda está triste.'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das descricoes da Pokédex em relacao ao original, incluindo habitat, comportamento, formas e medidas.',ids=range(791,1063))
