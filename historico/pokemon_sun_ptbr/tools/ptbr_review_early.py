from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
for n,fix in {
20:{1:r'Enfraqueca um pouco o Pokémon antes\nde tentar lancar uma Poké Bola nele!'},
21:{},
22:{**{i:r['target'].replace('UC ','UB ') for i,r in enumerate(read(bank_path('game_text',22))['records']) if 3<=i<=9},10:r'Fim da missao de proteger as Ultracriaturas!\nAlola brilha em todo seu esplendor',15:r'A festa pelo primeiro Campeao de Alola\ndurou até tarde da noite...'},
24:{1:'PAGER DE MONTARIA',8:'CONEXAO RÁPIDA',13:'POKÉCUIDADO',15:'Para onde deseja mover este ícone?'},
25:{0:r'Para se conectar, você e a outra pessoa\ndevem manter o dedo na tela inferior\ndos respectivos consoles.'},
26:{0:r'Você corre até o Centro Pokémon para\nproteger seus Pokémon exaustos de mais danos...',1:r'Você corre para casa para proteger seus\nPokémon exaustos de mais danos...'}
}.items():approve(n,fix,'Revisao bilíngue de tutoriais, menu, conexao, transicoes e protecao da equipe. Codinomes UB alinhados aos diálogos.')
