from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
for part in r'''47
0 Praca Festival
1,2 Fa do Festival
#59
0,9 o GTS
1 uma Troca Surpresa
2,11 o Ponto de Batalha
3 uma Troca por conexao
4 uma Batalha por conexao
5,14 a Praca Festival
6 uma missao
7 uma lotérica
8 uma casa mal-assombrada
10 a Troca Surpresa
12 a Troca por conexao
13 a Batalha por conexao
15 a missao
16 a lotérica
17 a casa mal-assombrada
18 a Conexao Rápida
#63
0 Equipe
#66
0 Confirmar
1 Velocidade do texto
2 Lenta
3 Normal
4 Rápida
5 Escolha uma das três velocidades de exibicao\ndo texto das mensagens.
6 Efeitos de batalha
7 Sim
8 Nao
9 Escolha se quer ver as animacoes dos golpes\ndurante as batalhas.
10 Estilo de batalha
11 Trocar
12 Manter
13 Escolha se quer receber a opcao de trocar de\nPokémon quando um Pokémon adversário desmaiar.
14 Caracteres
15 Hiragana
16 Kanji
17 Altere os caracteres japoneses.
18 Modo dos botoes
19 Padrao
20 =Equivalência entre os botoes L e A.
21 O Botao L pode ter a mesma funcao do Botao A.
22 Equipe/Caixa
23 Manual
24 Automático
25 Ao capturar um Pokémon com a equipe cheia, você pode\nescolher para onde enviar um Pokémon.
26 Deseja aplicar estas mudancas?
27 Sim
28 Nao
#82
0 Investida de Tauros
2 Busca de Stoutland
3 Empurrao de Machamp
5 Galope de Mudsdale
6 Nado de Lapras
7 Jato de Sharpedo
8 Voo de Charizard
#110
1 =Indicador L.
6 =Sigla de Pontos de Poder.
8 PS
9 Ataque
10 Defesa
11 At. Esp.
12 Def. Esp.
13 Velocidade
15 Poder
16 Precisao
18 Relembrar o golpe @?
19 Sim
20 Nao
21 Desistir de fazer @\nrelembrar o golpe?
22 @ relembrou o golpe\n@.@@
23 Escolha o golpe que será substituído\npor @.
24 1, [WAIT 20]2 e[WAIT 20]... [WAIT 20]... [WAIT 20]... Tcha-ram!@@\c\n@ esqueceu como usar\n@.\c\nE...\c\n@ relembrou o golpe\n@!@@
#111
0 Esquecer este golpe
1 Voltar à selecao de golpes'''.strip().split('\n#'):
    n,v=part.split('\n',1)
    entries(int(n),v,'game_text')
