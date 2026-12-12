from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [57,59,60,61,62,63,66]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''57.54 Agradecemos por participar da distribuicao!\nRetire seu presente com o entregador em\nqualquer Centro Pokémon.
57.150 Agradecemos por participar da distribuicao!\nVocê já retirou seu presente com o entregador.
59.3 uma Troca por Conexao
59.4 uma Batalha por Conexao
59.12 a Troca por Conexao
59.13 a Batalha por Conexao
60.2 O jogo vai escolher quem definirá\nas regras da batalha.\c
60.3 O jogo vai escolher quem definirá\nas regras da batalha.\c\nEm uma Batalha Múltipla, as equipes\ntambém serao definidas.\c
60.4 O jogo vai escolher quem definirá as regras.\nAguarde.
62.3 A conexao mudou para o modo\nsem fio local.\c
62.8 A comunicacao agora é pela internet.\c
66.13 Escolha se deseja que o jogo pergunte se\nquer trocar de Pokémon quando um Pokémon\nadversário desmaiar.'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 dupl={(rs[k]['source'],rs[k]['target']):v for k,v in fix.items()}
 for r in rs:
  pair=r['source'],r['target']
  if pair in dupl:fix[r['id']]=dupl[pair]
 approve(n,fix,'Revisao contextual bilíngue de menus, mensagens e comandos de interface.',ids=range(0,10000))
