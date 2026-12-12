from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
entries(0,r'''
0 Boas-vindas à Árvore de Batalha.\nSou a recepcionista.
1 Em que posso ajudar?
2 Sobre o que deseja saber?
3 Aqui você pode disputar vários tipos de batalha\ncom muitos Treinadores diferentes.\c\nEscolha entre Batalhas Individuais, Batalhas\nem Dupla e Batalhas Múltiplas.\c\nO desafio é ver quantos Treinadores você\nconsegue vencer em sequência.\c\nUma única derrota encerra sua sequência\nde vitórias. Você terá que recomecar do zero,\r\nentao tome cuidado.\c\nAo derrotar um Treinador, você ganha Pontos\nde Batalha, ou PB, que pode usar para recrutar\r\nTreinadores ou trocar por premios.\c\nQuanto mais vitórias seguidas você acumular,\nmais PB vai ganhar.\c\nDê o seu melhor e estabeleca um grande recorde!
4 Há três pontos importantes a lembrar ao\ncompetir na Árvore de Batalha.\c\nPrimeiro, as batalhas aqui seguem as\nRegras Ajustadas.\c\nTodo Pokémon acima do nível 50 terá seu\nnível reduzido para 50.\c\nSegundo, cada formato de batalha exige\num número específico de Pokémon.\c\nSao três para Batalhas Individuais e quatro\npara Batalhas em Dupla. Nas Múltiplas, cada\r\nTreinador precisa de dois Pokémon.\c\nPor fim, você nao pode repetir Pokémon\nnem itens na sua equipe.\c\nMas, em uma Batalha Múltipla, nao há problema\nse a outra pessoa da dupla tiver o mesmo\r\nPokémon ou item que você.
5 Esperamos ver você de novo.
6 Qual formato de batalha deseja?
7 Sua marca atual é de @\n@{vitória|vitórias seguidas}, @{senhor|senhorita} @.
8 Quer encarar o desafio de\nBatalhas Individuais?
9 Quer encarar o desafio de\nSuperbatalhas Individuais?
10 Quer encarar o desafio de\nBatalhas em Dupla?
11 Quer encarar o desafio de\nSuperbatalhas em Dupla?
12 Escolha seus Pokémon para a batalha.
13 Quer encarar o desafio de\nBatalhas Múltiplas?
14 Quer encarar o desafio de\nSuperbatalhas Múltiplas?
15 Quer se conectar a outro jogador para\nencararem o desafio juntos?
16 Vocês escolheram formatos de batalha\ndiferentes.\c\nConversem e decidam qual formato querem\nantes de voltar.
17 Escolha um Treinador para formar dupla\ncom você.
18 Muito bem. Que comece o desafio de\nBatalhas Individuais consecutivas!
19 Muito bem. Que comece o desafio de\nSuperbatalhas Individuais consecutivas!
20 Muito bem. Que comece o desafio de\nBatalhas em Dupla consecutivas!
21 Muito bem. Que comece o desafio de\nSuperbatalhas em Dupla consecutivas!
22 Muito bem. Que comece o desafio de\nBatalhas Múltiplas consecutivas!
23 Muito bem. Que comece o desafio de\nSuperbatalhas Múltiplas consecutivas!
24 Salvando... Aguarde.
25 Parabéns!\c\nQue vitória espetacular sobre uma Lenda das\nBatalhas! Receba estes Pontos de Batalha\r\npara comemorar sua conquista!
26 Parabéns!\c\nQue vitória espetacular sobre uma verdadeira\nLenda das Batalhas!\r\nReceba estes Pontos de Batalha para\r\ncomemorar sua conquista!
27 @ recebeu @ PB!
28 Agora já pode encarar o desafio de\nSuperbatalhas Individuais consecutivas,\r\n@{senhor|senhorita} @.
29 Agora já pode encarar o desafio de\nSuperbatalhas em Dupla consecutivas,\r\n@{senhor|senhorita} @.
30 Agora já pode encarar o desafio de\nSuperbatalhas Múltiplas consecutivas,\r\n@{senhor|senhorita} @.
31 Agradecemos sua participacao.\c\nO desafio de Batalhas Individuais terminou.\c\nAgora experimente as Superbatalhas Individuais.
32 Agradecemos sua participacao.\c\nO desafio de Batalhas em Dupla terminou.\c\nAgora experimente as Superbatalhas em Dupla.
33 Agradecemos sua participacao.\c\nO desafio de Batalhas Múltiplas terminou.\c\nAgora experimente as Superbatalhas Múltiplas.
34 Receba este carimbo pela sua gloriosa\nsequência de 50 vitórias!
35 A próxima é a batalha nº @.\nQuer continuar batalhando?
36 A batalha nº @ será contra uma Lenda das\nBatalhas. Podemos comecar?
37 Deseja fazer uma pausa no desafio?
38 O desafio foi interrompido.
39 Comunicando. Aguarde...
40 A música atual é\n@. Qual música\r\nquer ouvir?
41 Música definida.
42 Batalhar
43 Saber mais
44 Sair
45 Sobre a Árvore de Batalha
46 Regras de batalha
48 Batalha Individual
49 Superbatalha Individual
50 Batalha em Dupla
51 Superbatalha em Dupla
54 Batalha Múltipla
55 Superbatalha Múltipla
56 Continuar batalhando
57 Salvar recorde
58 Fazer uma pausa
59 ♪ “Treinador”
60 ♪ “Pokémon Selvagem”
61 ♪ “Pokémon Dominante”
62 ♪ “Kahuna da Ilha”
63 Mudar música
65 Cuido dos recordes da Árvore de Batalha.\nQuer ver seus resultados?
66 Que resultado quer ver?
67 Atual: @ @{vitória|vitórias seguidas}\nRecorde: @ @{vitória|vitórias seguidas}
68 A comunicacao sem fio está desativada.\nAtive a comunicacao sem fio.
70 Você nao pode formar dupla com este Treinador.
71 Recrutar
72 Você precisa de 10 PB para recrutar\num Treinador!
73 Recrutar um Treinador custa 10 PB.\nTudo bem?
74 Sua lista de Treinadores recrutados está cheia!\nQuem deseja remover?
75 Certo. Você vai desistir de recrutar\n@ @.
76 Certo. Você vai recrutar\n@ @.
78 @{Senhor|Senhorita} @!\c\nAceite este premio pela incrível marca\nde @ vitórias seguidas!
79 E isto também!
80 Depois de vencer tantos Treinadores de peso,\nvocê sente que já pode dominar um novo\r\nestilo de batalha...
81 Nas Batalhas Múltiplas, você pode formar dupla\ncom um Treinador que recrutou após uma\r\nBatalha Individual ou em Dupla aqui na\r\nÁrvore de Batalha.\c\nMas, antes de recrutar um Treinador,\nvocê precisa derrotá-lo.\c\nLembre-se de que nao é possível recrutar\nLendas das Batalhas.\c\nProcure alguém com quem goste de batalhar!
82 Sobre o recrutamento
83 ♪ “Meu amigo Hau”
84 ♪ “Gladio”
85 ♪ “Equipe Skull”
86 ♪ “Admin da Equipe Skull”
87 ♪ “Chefe da Equipe Skull”
88 ♪ “Fundacao Aether”
89 ♪ “Samina, versao 1”
90 ♪ “Samina, versao 2”
91 ♪ “Chegam as Ultracriaturas”
92 ♪ “Elite dos Quatro”
93 ♪ “Defesa do título da Liga”
94 ♪ “Pokémon Lendário”
95 ♪ “Batalha Real”
96 ♪ “Divindade Guardia”
97 ♪ “Chefe da Árvore de Batalha”
''','story_text')
