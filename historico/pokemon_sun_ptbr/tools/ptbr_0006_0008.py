from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
for part in r'''6
0 Deoxys está reagindo ao meteorito...\c\nQuer aproximar o Deoxys da sua equipe\ndo meteorito?
1 Qual Deoxys quer aproximar do meteorito?
2 O Pokémon nao está reagindo ao meteorito.
3 O Ovo nao está reagindo ao meteorito.
4 @ mudou de forma e agora tem\natributos equilibrados!
5 @ mudou de forma e agora tem\natributos melhores para atacar!
6 @ mudou de forma e agora tem\natributos melhores para se defender!
7 @ mudou de forma e agora tem\nmais Velocidade!
8 É um meteorito que caiu do espaco...
#7
0 Está cheio de caixas de papelao com\neletrodomésticos.
1 Está cheio de caixas de papelao com\neletrodomésticos.\c\nHm? Rotom quer investigar os motores\ndos eletrodomésticos...\c\nTudo bem?
2 A contragosto, Rotom desistiu de entrar\nem um motor...
3 Qual Rotom você vai deixar entrar em um motor?
4 Esse Pokémon nao pode entrar em um motor.
5 Um Ovo nao pode entrar em um motor.
6 Em qual eletrodoméstico você vai deixar\n@ entrar para ocupar o motor?
7 Micro-ondas
8 Máquina de lavar
9 Ventilador
10 Geladeira
11 Cortador de grama
12 Chamar de volta
13 Cancelar
14 @ entrou no motor.
15 @ está tentando aprender\n@.\c\nMas @ nao pode aprender mais\nde quatro golpes.\c\nEsquecer um golpe para dar lugar a\n@?
16 Desistir de aprender o golpe\n@?
17 @ nao aprendeu\n@.\c\n@ saiu do motor.
18 1, [WAIT 20]2 e[WAIT 20]... [WAIT 20]... [WAIT 20]... Tcha-ram!@@\c\n@ esqueceu como usar\n@.\c\nE...
19 @ aprendeu\n@!
20 @ esqueceu\n@...
21 @ já entrou no motor desse\neletrodoméstico.
22 @ saiu do motor.
23 @ nao entrou em nenhum motor.
24 A contragosto, @ desistiu de\nentrar em um motor...
#8
0 Conhece o Pokémon Furfrou?\c\nEle nao vive na regiao de Alola.\c\nMas, se você tiver um, faco a tosa por $500!
1 Ah, para com isso!\nVocê nao tem $500!
2 Ah, para com isso!\nVocê nao tem nenhum Furfrou com você!
3 Certo. Qual Furfrou você quer que eu tose?
4 Escolha um estilo.\nVou arrasar na tosa do seu Furfrou!
5 Corte Coracao
6 Corte Estrela
7 Corte Diamante
8 Corte Debutante
9 Corte Madame
10 Corte Cavalheiro
11 Corte Aristocrático
12 Corte Kabuki
13 Corte Faraó
14 Voltar ao natural
15 Deixa pra lá
16 Deixe comigo.\nPrimeiro vou cobrar os $500 da tosa.
17 Pronto. Vamos comecar.\n...Venha cá, meu querido Furfrou. ♪
18 Cric...[WAIT 5] Cric...[WAIT 5] Aaaaaai! ♪\nFurfrou! ♪ Que coisinha mais linda e fofa! ♪
19 Ah... ♪ Furfrou, que gracinha! ♪\n...Você também acha, né?
20 Quando quiser experimentar outro estilo,\né só voltar.
21 Quer que eu apare um pouquinho o pelo de\nFurfrou pra manter o @?
22 Quer que eu devolva ao seu Furfrou o visual\nnatural dele, é?
23 Ah, para com isso!\nNao dá pra tosar um Ovo!
24 Meu amor é só por Furfrou.\nNao toso nenhum outro Pokémon!
25 Hummm? Hummm? Mas assim vai ficar\ntudo igual.
26 Um Pokémon Poodle com o pelo fofinho...\nNunca vejo nenhum aqui em Alola.\c\nMeus dedos até cocam de tanta vontade\nde tosar um Furfrou.'''.strip().split('\n#'):
    n,v=part.split('\n',1)
    entries(int(n),v,'story_text')
