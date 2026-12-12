from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
entries(29,r'''
0 Use o GTS para depositar um Pokémon no\nservidor e trocar Pokémon com pessoas\ndo mundo todo!\n\n・ Procurar Pokémon\nA troca acontece se você puder depositar um\nPokémon que a outra pessoa quer.\n・ Depositar Pokémon\nA troca acontece se outra pessoa puder\ndepositar um Pokémon que você quer.
1 Verificando o estado do GTS...
2 O Pokémon que você depositou foi trocado!\c
3 Boas-vindas ao GTS!\nO que deseja fazer?
4 O Pokémon que você depositou voltou!\c
5 @Atencao!\n\n@Se ocorrer um erro de comunicacao ou se\n@o console desligar durante a troca, você\n@ficará um tempo sem poder trocar Pokémon.
6 Deseja sair do GTS?
7 Escolha o Pokémon que deseja.\c
8 Nenhum Pokémon encontrado.\c
9 Que Pokémon você procura?
10 Escolha o sexo do Pokémon.
11 Escolha o nível do Pokémon.
12 Incluir quem procura Pokémon Míticos\nou Lendários?
13 Nenhum resultado para estas condicoes!\c
14 Escolha com quem deseja fazer a troca.
15,36 Comunicando...\nAguarde um momento.
16 Procurando o Pokémon desejado...
17 Há um problema com este Pokémon.\c
18 Este Pokémon já foi trocado.\c
19 Quer retirar @?
20 Nao é possível escolher o sexo ao digitar\num nome.\c
21 Escolha as condicoes.
22 Filtrar por Pokémon desejado.
23 Filtrar por regiao.
24 Antes de depositar seu Pokémon, você precisa\ndecidir qual Pokémon quer receber.\c
25 Procurando mais resultados...\nAguarde.
26 Escolha o Pokémon que deseja.\c
27 A nova busca nao encontrou nenhum Pokémon.\c\nOs resultados da busca foram atualizados.\c
28 A nova busca nao encontrou nenhum Pokémon.\c\nEscolha um Pokémon de novo.\c
33 Escolha a mensagem que quer enviar\na quem fizer a troca com você.
34 @Atencao!\n\n@Se ocorrer um erro de comunicacao ou se\n@o console desligar durante o depósito de\n@um Pokémon, você ficará um tempo sem\n@poder trocar Pokémon.
35 @Atencao!\n\n@Se ocorrer um erro de comunicacao ou se\n@o console desligar durante a retirada de\n@um Pokémon, você ficará um tempo sem\n@poder trocar Pokémon.
37 Escolha o Pokémon que deseja.
38,75 Procurar Pokémon
39 Depositar Pokémon
40 Resumo de @
41 Pokémon desejado
42 =
43 Sexo
44 Nível
45 Opcoes
46 Buscar com estas condicoes!
47,74 Sair
48 =Espaco de interface.
49,52,67 Qualquer
53 1 a 10
54 11 a 20
55 21 a 30
56 31 a 40
57 41 a 50
58 51 a 60
59 61 a 70
60 71 a 80
61 81 a 90
62 91 ou mais
63 Qual Pokémon?
64 Incluir
65 Nao incluir
66 Pokémon que a pessoa quer
68 Pokémon que você tem
69 Regiao
70 Mesma regiao que a sua
71 Regiao diferente da sua
72 Filtrar com estas condicoes.
73 Retirar
76 =
77 =
78 =
79 Pokémon depositado no GTS
80 =
81 =
82 =
83 =Letra isolada da interface original.
85 Item segurado
86 Nenhum
87 =
88 <Mensagem de @>
89,90 =
91 Confirmar
92 Por favor, troque Pokémon comigo.\nAgradeco desde já!
93 Quero um Pokémon que me ajude\nna minha aventura.
94 Quero um Pokémon forte nas batalhas.
95 Quero um Pokémon que você criou com\ncarinho desde que saiu do Ovo.
96 Quero completar minha Pokédex.
97 Quero preencher minha Pokédex com dados\nem outros idiomas.
98 Quero um dos seus queridos Pokémon que\nvocê batizou com um apelido.
99 Criei este Pokémon com muito carinho.\nSe quiser, faca uma troca comigo.
100 Este Pokémon acabou de sair do Ovo.\nPor favor, cuide bem dele.
101 Criei este Pokémon pra ele arrasar\nnas batalhas.
102 Este Pokémon tem muito potencial.\nSe quiser, cuide dele.
''','game_text')
