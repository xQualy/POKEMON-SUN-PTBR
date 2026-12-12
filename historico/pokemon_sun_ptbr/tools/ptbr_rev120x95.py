from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [120]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''113 Sao raros e correm muito rápido. Quem\nencontra um desses Pokémon tem muita sorte.
123 Quando jovens, vivem juntos no interior das\nmontanhas. Lá, treinam para lutar com as\nfoices e se mover em alta velocidade.
131 A caca ilegal quase levou esses Pokémon à\nextincao. Depois das medidas de protecao,\npassou a haver até exemplares demais.
147 Depois de 10 horas de luta, um pescador\nconseguiu tirar um destes Pokémon da água\ne confirmar sua existência.
222 Mareanie o persegue pelos ramos na cabeca.\nPor vezes, quebra os próprios ramos para\ndistrair Mareanie e fugir.'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das descricoes da Pokédex em relacao ao original, incluindo habitat, comportamento, formas e medidas.',ids=range(95,271))
