from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
for part in r'''84
12 Precisa de ajuda? Dê um toquinho bem no meio\ndo meu mapa! Mas sem forcar, hein! Zz-zzt!
13 Marquei a Escola de Treinadores como destino!\nBora botar o pé na estrada! Zzzt!
14 Na Escola de Treinadores, os Treinadores vao\npra aprender ou sao eles que ensinam, zzz?
15 Ache os quatro Treinadores Pokémon! Zzz-zzzt!\nAchou, batalhou, ganhou!
16 Zzrt?! Já te chamaram na diretoria?\n@{Menino levado|Menina levada}! Pro 2º andar, já!
17 Hau’oli está pronta pra nós e eu pra ela, zzz!\nVamos! A cidade grande está chamando!
18,31 Zzrt?! É pra fazer carinho naquele baita Tauros?!\nSe eu tivesse pulso, estaria a mil!
19 O próximo destino é um local de teste, zzz.\nCoragem! Rumo à Caverna Verdant!
20 Confusao nos Campos de Frutas?! Vá lá!\nMeu estoque de Frutazzz corre perigo!
21 Hora do treino! Hora do teste!\nVamos invadir a Caverna Verdant! Zzt!
22 Esses Pokémon sao ferinhas de respeito, zzz!\nBoa sorte pra chegar ao fundo da caverna!
23 Agora, pro coracao da caverna! Chegou a hora\nde por as maos no primeiro Cristal Z! Zzzt!
24 Faz tempo que você nao batalha com Hau, zzz...\nParece que ele quer fazer disso um hábito!
25 Zzt! Chegou a hora de enfrentar o próprio Hala!\nRumo à Vila Iki... se tiver coragem!
26 É bom ir ao encontro do kahuna Hala.\nEle deve estar lá pela Vila Iki, zzz...
27 Uma batalha Pokémon com o grande kahuna Hala!\nEstou até formigando. Pareco do tipo Elétrico! Ha!
28 Já avisou sua mae que vai sair em aventura?\nEntao a próxima parada é a Marina, zzz!
29 Quando quiser dar o fora daqui, é só ir pra\nMarina e zarpar! Zz-zz-zz!
30 Zzzzzrrt!\nMuito prazer! Cuidado comigo, tá?
32 Nao sei você, mas eu quero dar uma volta por\nHau’oli. Principalmente pela praia!
33 Hau’oli tem um monte de prédios altos, zzz-zzt!\nTem até um posto de turismo só dela!
34 Quanta loja em Hau’oli, zzz! Tem até loja de\nroupas. Se eu tivesse um corpo, ia lá!
35 Até reparticao pública tem em Hau’oli. Tudo\no que se quer num paraíso, né? Zzz-zzt!
36 Ouvi alguém dizer Equipe Skull?\nNa Marina? Zz-zz-zz!
37 Equipe Skull ou malasadazzz...\nComo escolher? Quero ver os dois!
38 Opa! Uma batalha contra os cabecazzz-ocas\nda Equipe Skull na Marina? Estou dentro!
39 Saudacoes! É o Capitao Ilima! Zz-zz-zz!\nAposta quanto que ele é forte como pensa?
40 Quer ver de novo o gala Ilima? Ele está te\nesperando na entrada da caverna dele, zzz!
41 Aonde será que Lílian foi? A Rota 3 nem é\ntao grande, mas é bem deserta, zzz...
42 Zzt! Depressa, vá salvar Nebby!\nNós, Pokémon pequenos, precisamos de ajuda!
43 Belo resgate, @{garotao|mocinha}! Vamos sair daqui antes\nque um espirro me jogue pra fora da Dex!
44 Um Pokévisor?! Quero testar! Zzz-zzt!\nAcho que nunca mais vou querer sair da Pokédex!
45 Quem acha fica! E esse Pokévisor é meu, zzz!\nAperte [U+E005] sempre que o ícone mudar!
46 Na Rota 2, a diversao vem em dobro, zzz!\nPra comecar, tem dois mais dois prédios pra ver!
47 Acho que vi algo na entrada da Rota 2...\nAlgo que eu preferia nao ver de novo...
48 O que será que tem além da Rota 2, zzz?\nÉ emocao demais! Mal posso esperar!
49 Chega de tirar todo mundo do sufoco!\nVamozzz logo fazer esse teste!
50 Até que enfim vamos enfrentar o tal do Ilima!\nEstou formigando de emocao! Ou é eletricidade...
51 Entao esta é a Cidade de Heahea? Já vejo o mar!\nVamos explorar a cidade antes de ir!
52 Zzz-zzt! Meu sentido Rotom disparou!\nTem um belo prédio pra explorar logo ali!
53 Zmm! Sina e Dexio têm cheiro de desafio!\nDá pra sentir o poder que vem deles!
54 Subindo a Rota 4 tem uma vila nova pra nós!\nNada me anima como um destino novo, zzz!
55 Ahhh... Que lugar dos bons, sabe?\nAcho que vou gostar daqui, cumpadre.
56 A Rota 5 tem fama entre os Treinadores de ser\nótima pra treinar a equipe! Zzzt!
57 Próximo teste, Colina Brooklet! Brooklet é um\nriachinho ou um livrinho? Zzz?
58 Vamos seguir Lana e ver o que tem lá na frente!\nTomara que seja algo bom, zzz!
59 O que está espirrando água, hein? Vá ver!\nMas nao me derrube! Nao sou à prova d’água!
60 Nao ouve o barulho de água lá na frente?\nEu nem tenho orelhazzz e estou ouvindo! Zz-zzt!
61 Mais água espirrando de um jeito suspeito!\nNem uma gotinha em mim, por favor, zzz!
62 Zrt?! Mas como...?! Quando Lana passou por nós?\nEssa menina deve ter um superpoder secreto!
63 Vamos até o fundo da Colina Brooklet?\nSei nao, zzz... Estou com um mau pressentimento!
64 Zzzrt... A-aquele aguaceiro ali...\nSerá que é só mais um Wishiwashi?
65 Tenho quase certeza de que vi algo parecido\ncom uma cidade mais adiante na Rota 6. Zzzrt?
66 Epa! Tá esperando o quê? Vamozzz!\nQuero ver o Domo da Batalha Real de perto!
67 Meus circuitos acenderam! Que eletrizante!\nVamos curtir o Domo da Batalha Real, zzz!
68 A Rota 7 leva ao Parque do Vulcao Wela, zzz.\nCuidado pra nao entrar numa fria... ou quente!
69 Tinha algo diferente entre a primeira danca\ne a segunda?! O que foi que me escapa, zzz?!
70 Passe pela barricada do capitao e voe pra\npróxima aventura! Você tá pegando fogo! Zzzt!
71 O próximo teste fica depois da Rota 8, onde\na maresia é ótima pra enferrujar minhas pecazzz!
72 Zzrt? Terceiro teste na Ilha de Akala?\nRumo à Selva Lush! Parece um luxo!
73 Zzzrmmm... Nao sou muito fa de selvas...\nCadê aquelas máquinas aconchegantes, hein?!
74 Zuuu-hu! Hora de botar a mao na massa!\nO Pokémon Totem vai aparecer num instante!
75 O professor nao mandou você ir ao Laboratório\nde Pesquisa Dimensional? Zzz-zzrt?
76 Rumo ao Laboratório de Pesquisa Dimensional!\nZzzp! Mas as dimensoes da minha Dex sao ideais...
77 O quê? O professor acha que só temos tempo\npra ler coisas e falar com o pessoal, zzz?
78 Túnel de Diglett? Que turma de sorte...\nTambém queria um lugar com o meu nome! Zzzt!
79 Saindo deste túnel, vamos estar a um passo\nda Cidade de Konikoni, @{garotao|garota esperta}! Zzzzp!
80 Zzzrrr... Qual é a loja de Olivia?\nPor que nao programaram isso no meu mapa?
81 Agora, Ruínazzz da Vida! Vá pro leste pela\nRota 9 e diga adeus à civilizacao!
82 Acho que gostei daquela moca da Fundacao\nAether... Você viu, zzt? Ela olhou pra mim?
83 Nada como vencer os tontozzz da Equipe Skull!\nAgora, de volta ao caminho das Ruínas da Vida.
84 Que tipo de Pokémon a kahuna Olivia vai usar?\nEu aposto em... Pedra.
85 Conhece o Grande Rezzzort Hano, né?\nÉ só o hotel mais famoso de Alola!
86 Quer conhecer a prezzzidente?\nEla deve estar por aqui, né?
87 Zzrt?! Nunca vi um Pokémon assim!!\nV-vamos mesmo encarar essa... essa coisa?!
88 Jardim de Malie? Nunca ouvi falar, zzz.\nComo será esse lugar, hein? Zzzr?
89 Hum... entao... cadê o professor, zzz?\nFoi ele que mandou a gente vir aqui, né?'''.strip().split('\n#'):
    n,v=part.split('\n',1)
    entries(int(n),v,'game_text')
