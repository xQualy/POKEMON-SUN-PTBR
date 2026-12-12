from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
for n in [77,78,79,80,81,83]:
 fix={}
 if n==77:
  for r in read(bank_path('game_text',n))['records']:
   if r['id'] in (9,10,11,12,74,75):fix[r['id']]=r['target'].replace('Ilha de ','Ilha ').replace(r'na seleta\nloja Antiguidades das Eras, no Distrito',r'na famosa\nloja Antiguidades das Eras, no Distrito')
 if n==78:
  fix={r['id']:r['target'].replace('por conexao','por Conexao').replace('por\nconexao','por\nConexao') for r in read(bank_path('game_text',78))['records']}
 if n==79:fix[1]=r'As regras de batalha salvas no Cartao SD\nestavam corrompidas.\c\nAs regras afetadas foram apagadas.\c'
 if n==81:fix={44:'Fita de Mestre da Esperteza',45:'Fita de Mestre do Vigor',68:r'Fita por ter sido escolhido como modelo\npara um belo desenho na regiao de Hoenn.',86:r'Fita para quem conquistou o título\nno Campeonato Mundial Pokémon.',94:r'Fita para um Pokémon que representou a\nEsperteza com perfeicao nos Concursos\nPokémon.',95:r'Fita para um Pokémon que representou o\nVigor com perfeicao nos Concursos Pokémon.'}
 if n==83:fix={14:r'Há ondulacoes na água...\nQuer usar a Pokémontaria?',21:r'Qual Pokémon de Montaria deseja usar?\nAperte X para ver o que cada um faz.'}
 approve(n,fix,'Revisao de interface, montarias, ilhas, regras de batalha, salvamento, fitas e termos dos concursos.')
