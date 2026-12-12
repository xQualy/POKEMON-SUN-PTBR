"""Individual translation: Verdant trial completion."""
from story_batch import put,make_branch
put(93,{
0:r'Sou um Guia de Prova. Ajudo os jovens\nque participam do desafio das ilhas.',
1:r'Parece que '+make_branch('NUMBRNCH',0,'falta','faltam')+r' [VAR NUM1(0000)] Pokémon para\nvocê e sua equipe provarem seu valor.',
2:r'Fantástico!\nVocê mostrou sua forca aos três Pokémon!\c\nPode seguir em frente!',
3:r'Aonde vai? O objetivo da prova\né pegar o Cristal Z, lembra?',
4:r'Só de tentar a prova já é bem difícil.\nE você conseguiu o Cristal Z e terminou!\r\nVou ficar de olho no seu futuro como Treinador!',
5:r'Ah, desculpe, mas só posso deixar você passar\ndepois que vencer os três Pokémon da prova!',
})
put(94,{
0:'Ei, ei, ei![VAR 0114(0032)]',
1:r'Os ladroes de Frutas voltaram... de novo!\nLembra da gente?[VAR 0114(0031)]',
2:'Claro que lembro',3:'Desculpe, quem sao vocês?',
4:r'Caramba! Mesmo sendo a cara um do outro?\nAté que isso é impressionante![VAR 0114(0031)]',
5:'Ah, já sei...[VAR 0114(0032)]',
6:r'Só porque a gente trocou de lugar,\nvocê nao reconhece mais a gente?![VAR 0114(0032)]',
7:r'E quem liga pra isso?!\c\nA gente veio estragar a prova d'+make_branch('GENDBR',0xFF,'ele','ela')+r'![VAR 0114(0031)]',
8:r'Ah, é mesmo! Bora pegar\nesse Pokémon, mano![VAR 0114(0032)]',
9:'Que história é essa?[VAR 0114(0031)]',
10:r'Sério isso?! Nao entra na minha cabeca!\nEssa crianca é forte demais![VAR 0114(0032)]',
11:r'Nao, nao é só isso. Essa crianca\né um perigo, mano![VAR 0114(0031)]',
12:r'Sei nao, cara...\nEsse lugar inteiro nao é encrenca?![VAR 0114(0032)]',
13:r'É, mano! É mesmo!\c\nAquele bicho é tao forte que os Pokémon\ncomuns nem querem sair pra batalhar![VAR 0114(0031)]',
14:r'Ei, crianca! Sabe que tem um Pokémon\nforte demais escondido por aqui, né?\r\nEu corria se fosse você.[VAR 0114(0032)]',
15:r'Nao, a gente nao vai sair assim!\nTemos que dar o troco!\c\nVai até aquela toca e pega\naquele [VAR PKNAME(0001)] escondido![VAR 0114(0031)]',
16:r'É sério?! Tá bom!\nNao vou esquentar a cabeca com você![VAR 0114(0032)]',
17:r'Ei, será que todas essas tocas\nsao ligadas ou algo assim?\c\nSe forem, basta a gente plantar os pés aqui\nque ninguém sai desses buracos, né?[VAR 0114(0032)]',
18:r'Ei, ei, ei! Pode sair!\c\nVou te fazer virar homem... quer dizer,\num Pokémon capaz de encarar o chefao lá dentro![VAR 0114(0031)]',
19:r'Ei, ei, ei, mano!\nJá tá desistindo?![VAR 0114(0032)]',
20:'Ah, cansei disso! Tô fora![VAR 0114(0031)]',
})
put(95,{
0:r'Há uma pequena toca aqui...\nQuer olhar dentro dela?',2:'Nao há nada dentro...',
7:'Eu naoooo!!',8:'Sai-foraaa!',9:'Descuuulpaaa!',10:'Cai-fooraa!',
})
put(96,{
0:r'Sim, [VAR TRNAME(0000)]?\c\nGostaria de desistir para se preparar\nmelhor para a minha prova?\c\nLembre-se de que, se desistir agora,\nterá que recomecar do início![VAR 0114(000C)]',
1:r'Entendo.\c\nInfelizmente, vou ter que pedir que faca\nos preparativos necessários\r\ne depois volte para tentar novamente.[VAR 0114(000C)]',
2:r'Otimo!\c\nEntao vá derrotar os três Pokémon.\c\nSó assim poderá pegar o Cristal Z\nque está na última camara da caverna![VAR 0114(000C)]',
3:r'Sim, [VAR TRNAME(0000)]? Imagino que queira\ntentar minha prova novamente.[VAR 0114(000C)]',
4:'Muito bem, que comece a prova![VAR 0114(000C)]',
5:r'Entendo.\c\nInfelizmente, vou ter que pedir que faca\nos preparativos necessários\r\ne depois volte para tentar novamente.[VAR 0114(000C)]',
})
put(97,{
0:r'Você sente um olhar penetrante,\nque parece atravessar você... Mas de onde vem?',
1:'Quer pegar o Cristal Z no pedestal?',
})
put(98,{
0:r'[VAR PKNAME(0000)], o Pokémon Totem\nda Caverna Verdant, apareceu!',
1:'Thhhh!',2:'Thhhh!',
3:r'[VAR PKNAME(0000)] desapareceu em algum lugar\ndentro da caverna...',
4:r'Você estendeu a mao para pegar\no Cristal Z no pedestal!',
},preserved=(1,2))
put(99,{
0:'Você é incrível como Treinador![VAR 0114(000C)]',
1:r'Você conseguiu derrotar o Pokémon Totem\nque treinei para ficar tao poderoso...\r\nNem sei o que dizer![VAR 0114(000C)]',
2:r'Trabalhando em harmonia com seus Pokémon,\nvocê concluiu a prova de Ilima!\r\nSeu talento como Treinador é fenomenal![VAR 0114(000C)]',
3:r'Parabéns, [VAR TRNAME(0000)]!\nAgora o Cristal Z do pedestal é seu![VAR 0114(000C)]',
})
put(100,{
0:r'Você estendeu a mao para pegar\no Cristal Z no pedestal!',
1:r'Você obteve um Cristal Z do tipo Normal!\nO Normalium Z é seu!',
2:r'Você colocou o Normalium Z\nno Bolso de Cristais Z da Bolsa.',
})
put(101,{
0:r'O que você acabou de receber\né o Cristal Z do tipo Normal![VAR 0114(000C)]',
1:'Ele é conhecido como [VAR COLOR(0001)]Normalium Z![VAR COLOR(0000)][VAR 0114(000C)]',
3:r'Se deixar um Pokémon que saiba usar\num golpe do tipo Normal segurar esse cristal...[VAR 0114(000C)]',
4:r'e fizer uma pose elegante como esta...\c\npoderá fortalecer um golpe do tipo Normal\nao liberar o Poder Z![VAR 0114(000C)]',
5:'Continuando...[VAR 0114(000C)]',
6:r'Ah, sim. Antes de tudo,\nesqueci de mencionar uma coisa.[VAR 0114(000C)]',
7:'Os Pokémon Totem![VAR 0114(000C)]',
8:r'Em todo local de prova de um capitao,\nvocê encontrará um Pokémon\r\nparticularmente forte, como [VAR PKNAME(0001)] agora.[VAR 0114(000C)]',
9:r'Esses Pokémon podem [VAR COLOR(0001)]chamar aliados[VAR COLOR(0000)]\ndurante a batalha para reforcar seu ataque.\c\nNao é uma tática muito comum em outras regioes.\c\nTalvez os Pokémon de Alola tenham\nmais inclinacao para ajudar uns aos outros.[VAR 0114(000C)]',
10:r'Agora que você derrotou o Pokémon Totem\ne provou seu valor, já pode tentar\r\ncapturar qualquer Pokémon que encontrar\r\naqui na caverna.\c\nAliás, tome algumas Grandes Bolas.[VAR 0114(000C)]',
11:r'E deixe eu cuidar dos seus Pokémon\ndepois de todo o esforco que fizeram lá dentro![VAR 0114(000C)]',
12:r'Se terminamos aqui, tenho algo interessante\npara mostrar. Venha comigo à Rota 3.[VAR 0114(000C)]',
})
put(102,{
0:r'Saudacoes.\nSou eu, o capitao Ilima.[VAR 0114(000C)]',
1:r'Ao viajar pelas ilhas de Alola, você verá\nbarreiras dos capitaes em alguns lugares.[VAR 0114(000C)]',
2:r'Essas barreiras marcam áreas onde\nhá Pokémon particularmente fortes.\c\nQualquer pessoa pode passar por elas, claro,\nse tiver um Treinador forte acompanhando.\c\nQuem faz o desafio das ilhas pode passar\npelas barreiras ao concluir as provas.[VAR 0114(000C)]',
3:r'Tudo pronto?\c\nEntao contemple o poder de um capitao![VAR 0114(000C)]',
4:r'Pronto!\nSeu mundo ficou um pouco maior.[VAR 0114(000C)]',
5:r'Sou o único capitao da Ilha Melemele.\nPortanto, minha prova é a única daqui.[VAR 0114(000C)]',
6:r'Agora que concluiu a prova, vá avisar\no kahuna da nossa ilha, Hala![VAR 0114(000C)]',
})
