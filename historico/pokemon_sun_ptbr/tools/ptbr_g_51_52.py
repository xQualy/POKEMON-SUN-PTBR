from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
for part in r'''51
0 \nPreparando o jogo para carregar e criando\ndados adicionais.\n\nNao retire o Cartao SD nem desligue\no console.
1 Use o direcional + para escolher um idioma.\nAperte o Botao A para confirmar.\n\n@Depois de escolhido, o idioma nao poderá\nser alterado durante o jogo.@\n\nEm caso de dúvida, peca ajuda para\nescolher o idioma.
2 \n\nQuer iniciar o jogo neste idioma?\n\n@Depois de escolhido, o idioma nao poderá\nser alterado durante o jogo.@
3 \n\nQuer iniciar o jogo neste idioma?\n\n@Depois de escolhido, o idioma nao poderá\nser alterado durante o jogo.@\n\nVocê pode alternar entre hiragana e kanji\nem Opcoes no menu.
4 Jogar em
5 Idioma selecionado
6 Suas configuracoes foram salvas.
7 Você recebeu uma mensagem do Professor\nKukui, direto da regiao de Alola!
8 =Nome da opcao English que seleciona o idioma do mod.
9 Espanhol
10 Francês
11 Alemao
12 Italiano
13 Japonês
14 Coreano
15 Chinês simplificado
16 Chinês tradicional
17 Iniciar jogo
18 Escolher idioma
19 Hiragana
20 Kanji
21 Os dados salvos do jogo estao corrompidos.\n\nAcesse o Menu HOME e consulte o manual\ndeste programa.
22 Os dados adicionais no Cartao SD estao\ncorrompidos.\n\nAperte o Botao A para reinicializar os dados\nadicionais.
23 Nao foi possível reconhecer o Cartao SD.\n\nFeche o jogo e inicie-o de novo.
24 Os dados salvos sao incompatíveis com esta\nversao e nao podem ser usados.\n\nAcesse o Menu HOME e consulte o manual\ndeste programa.
25 Reparando os dados salvos.\n\nNao desligue o console.
26 Nao há espaco suficiente no Cartao SD\npara iniciar o jogo.
#52
0 Iniciar Competicao Presencial
1 Sim
2 Nao
3 Procurar adversário
4 Ver partida anterior
5 Cancelar participacao
6 Ver Vídeo de Batalha
7 Ver resultados anteriores
8 Receber por infravermelho
9 Receber por código QR
10 Competicao Presencial
11 No modo Competicao Presencial, você pode\ncompetir com outras pessoas.\n\nPara saber mais sobre as competicoes oficiais,\nconsulte o site oficial de Pokémon.
15 Resultados de @
16 Nº de batalhas:
20 Vitórias:
22 Derrotas:
28 Adversário
32 @ venceu!
33 Empate!
34 @ venceu por decisao.
35 @ venceu porque o tempo\nde @ acabou.
36 @ venceu porque\n@ desistiu.
40 =Indicador L.
41 Boas-vindas à Competicao Presencial!
42 Para participar da Competicao Presencial,\nvocê precisa de um ID Digital de Jogador.\c\nComo deseja recebê-lo?
43 Alinhe os sensores infravermelhos para\nreceber um ID Digital de Jogador.
44 Recebimento do ID Digital de Jogador cancelado.\c
45 Você recebeu um ID Digital de Jogador.\c
46 Nao foi possível receber o ID Digital de Jogador.\nTente de novo.\c
47 Parabéns por concluir as partidas previstas!\c
48 Verificando o Cartao SD...\nNao desligue o console.
49 O Cartao SD está cheio. Nao foi possível\nsalvar o registro da batalha.\c
50 O registro da batalha está corrompido.\nNao é possível reproduzir o vídeo.\c
51 Deseja cancelar a busca?
52 Cancelando a busca.
53 Registre a Equipe de Batalha que vai participar\nda competicao.
54 Deseja cancelar sua inscricao em\n@?
55 Se cancelar sua participacao, você nao poderá\nmais jogar nesta competicao!\c\nQuer cancelar sua participacao em\n@?
56 Sua participacao em\n@\r\nfoi cancelada e sua Equipe de Batalha\r\nfoi desbloqueada.\c
57 Registro da Equipe de Batalha cancelado.\c
58 O que deseja fazer?
59 Você ainda nao disputou nenhuma partida!\c
60 Procurando um Treinador adversário...\nAperte o Botao B para cancelar.
61 Comunicando...\nAguarde um momento.
62 Aperte o Botao A ao sinal de início.
63 Os regulamentos da competicao nao coincidem.\c
64 Esta é a partida anterior.\nDeseja assistir ao Vídeo de Batalha?
65 Nenhum registro de batalha encontrado.\c
66 Dados enviados.\c
67 Desistir de registrar sua Equipe de Batalha?
68 Salvando...
69 Você está participando ou já participou\ndesta competicao.\c
70 Registrar Equipe de Batalha
71 Sua participacao em\n@\r\nfoi cancelada.\c
72 Você nao pode participar desta competicao.\c'''.strip().split('\n#'):
    n,v=part.split('\n',1)
    entries(int(n),v,'game_text')
