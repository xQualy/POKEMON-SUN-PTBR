"""Story continuation: Poni Canyon, its trial, and the altar flutes."""
from story_batch import put
from text_codec import make_branch

put(306,{
0:'[VAR TRNAME(0000)]![VAR 0114(0006)]',
1:'Há uma flauta sobre um pedestal muito antigo...',
2:'Quer pegar a flauta?',3:'Você obteve a Flauta do Sol!',4:'Você obteve a Flauta da Lua!',
5:r'Agora temos a Flauta do Sol\ne a Flauta da Lua![VAR 0114(0006)]',
6:r'Nao sei se vao mesmo chamar\no Pokémon Lendário, mas podemos tentar!\c\nPelo menos teremos tocado as flautas\ncomo oferenda, como as pessoas faziam antes.\c\nObrigada por chegar até aqui comigo,\n[VAR TRNAME(0000)]![VAR 0114(0006)]',
7:r'Vamos encontrar o chefe do povo do mar\ne voltar para a Ilha Poni![VAR 0114(0006)]',
},preserved=(0,))
put(307,{
0:r'Olha só, participante do desafio!\nVao tocar as flautas no altar?\c\nO altar fica depois do Grande Canion de Poni.\nÉ um longo caminho até lá.\r\nParece uma prova da própria natureza.\c\nBoa sorte, amigos.\c\nE que tal passarem na casa de Hapu\npara avisar que estao de partida?',
})
put(308,{
0:'Lá vêm eles![VAR 0114(0031)]',
1:r'Vocês sao da Equipe Skull.\nO que querem de nós?[VAR 0114(0006)]',
2:r'Ouvi falar de vocês, cabecas-ocas, na Aether.\c\nSabem mesmo de um jeito\nde salvar nosso Guzma?![VAR 0114(0031)]',
3:r'Vamos fazer vocês falarem,\nnem que doa até os ossos![VAR 0114(0032)]',
4:'Tá, quem ficou doendo até os ossos fui eu! Ai![VAR 0114(0032)]',
5:r'Nao importa! Vamos atacar com todos\nos nossos Pokémon de uma vez, crianca!\c\nVamos dar 200 por cento pra salvar nosso Guzma![VAR 0114(0031)]',
6:r'Você me venceu, mas nao desisto!\nSou da Equipe Skull! Somos teimosos demais![VAR 0114(0031)]',
7:r'Já chega.\nNinguém gosta de quem nao sabe perder.[VAR 0114(0018)]',
8:r'Humpf. Você, garota...\c\nLílian, nao é?[VAR 0114(0018)]',
9:'Finalmente está pronta para fazer isso?[VAR 0114(0018)]',
10:r'Para ser sincera, tratei você muito mal.\c\nMesmo só cumprindo ordens da presidente,\nnao devia ter feito tudo aquilo.\c\nMas sei que pedir desculpas agora talvez\nseja tarde demais para você me perdoar.[VAR 0114(0018)]',
11:r'Sabe, Guzma...\c\nEle gosta muito da presidente.\c\nEla é a única adulta que pareceu\nreconhecer a forca dele.[VAR 0114(0018)]',
12:r'A presidente...\c\nMinha mae é...\nEla é egoísta.\c\nSó dá seu amor a quem considera digno,\nsem se importar se a pessoa o quer ou nao.[VAR 0114(0006)]',
13:r'Mas vou salvá-la.\nAinda preciso dizer uma coisa a ela.\c\nE acho que posso salvar Guzma também.[VAR 0114(0006)]',
14:r'Sabe... no fundo, você é um pouco\nparecida com a presidente.\c\nSeguiu outro caminho, mas vejo que tem\na mesma forca nas suas conviccoes.[VAR 0114(0018)]',
15:r'Traga Guzma de volta, se puder.\nSei que nao tem motivo para ajudar...\c\nMas ninguém pode reparar seus erros\nse nao estiver mais aqui.[VAR 0114(0018)]',
16:r'E você, [VAR TRNAME(0000)].\nParece que era especial mesmo.\c\nNao enfrentou só a Equipe Skull.\nTambém encarou a escuridao dentro da Aether.\c\nVocê é de verdade.\nO Treinador Pokémon mais autêntico que já vi.[VAR 0114(0018)]',
17:r'Cuide bem da nossa princesinha aqui.\c\nÉ meu jeito de pedir desculpas, tá?\nPegue. É o Poisonium Z.[VAR 0114(0018)]',
18:r'Ah, é...\c\nVocê ganhou sua primeira pedra direto de\nTapu Koko, nao foi, [VAR TRNAME(0000)]?\c\nCuide bem dela.\nEssa sua Pulseira Z é muito especial.[VAR 0114(0018)]',
19:r'Um Treinador só é Treinador\ngracas aos Pokémon que o acompanham.\c\nSe esquecer disso, vai atrair\na fúria dos tapu sobre você.\c\nMas acho que você vai ficar bem.[VAR 0114(0018)]',
20:'Vou embora.[VAR 0114(0018)]',
21:r'Até a Equipe Skull tem seu lado bom, pelo visto...\c\nObrigada por me ajudar de novo, [VAR TRNAME(0000)].\nDeixe-me agradecer à sua equipe também![VAR 0114(0006)]',
22:r'Muito bem, [VAR TRNAME(0000)]!\nVamos ao altar!\c\nO Grande Canion de Poni fica logo adiante![VAR 0114(0006)]',
})
put(309,{
0:'Deu tudo certo?[VAR 0114(000B)]',1:'Sim, deu![VAR 0114(0006)]',
2:r'Mas [VAR TRNAME(0000)] precisou me tirar\nde vários apuros, como sempre.[VAR 0114(0006)]',
3:r'Nada de errado nisso.\c\nAs pessoas nao sobrevivem sozinhas.\nPrecisam ajudar umas às outras.\c\nCom os Pokémon é igual.\c\nEra o que meu avo dizia.[VAR 0114(000B)]',
4:'Ni-hiii!',
5:r'Quero ver sua habilidade em batalha,\n[VAR TRNAME(0000)], que faz Lílian sorrir tanto.[VAR 0114(000B)]',
6:r'Isso mesmo! É minha grande prova!\c\nPosso ser jovem, mas nao vou ficar\natrás de nenhum dos outros kahunas!\c\nTenho certeza de que meus lacos com Mudsdale\ne o resto da minha equipe sao os mais fortes\r\nque encontrará em toda Alola![VAR 0114(000B)]',
7:r'Quer enfrentar a mim e aos meus Pokémon\ncom toda a nossa forca?[VAR 0114(000B)]',
8:'Só se encarar toda a minha',9:'Preciso me preparar antes',
10:'Entao vou esperar.[VAR 0114(000B)]',
11:r'Sou a kahuna Hapu!\c\nE transformei a Pedra Cintilante que o tapu\nme confiou na minha própria Pulseira Z![VAR 0114(000B)]',
12:r'Ter uma Pulseira Z como nós, [VAR TRNAME(0000)],\nsignifica batalhar com o tapu ao nosso lado.[VAR 0114(000B)]',
13:r'Esta é a primeira grande prova da kahuna Hapu!\c\nVou enfrentar você com tudo que tenho![VAR 0114(000B)]',
14:r'Ahaha! Nao se apresse, [VAR TRNAME(0000)]!\nVeja como estao seus Pokémon.\c\nPrecisamos deixá-los na melhor forma\npara a batalha ser justa.[VAR 0114(000B)]',
15:r'Oh...\nVocê mostrou a que veio.[VAR 0114(000B)]',
16:r'Foi divertido.\c\nParece que nao consigo vencer você,\nmesmo dando tudo de mim...\c\nObrigada pela oportunidade, [VAR TRNAME(0000)].\nAprendi bastante com ela.[VAR 0114(000B)]',
17:r'Tome seu Cristal Z do tipo Terrestre...\nEste Groundium Z é seu![VAR 0114(000B)]',
18:'Vou ensinar a pose também. Olhe aqui![VAR 0114(000B)]',
19:'Iá![VAR 0114(000B)]',
20:r'Ufa...\c\nPreciso aplaudir você, Lílian.\nFez amizade com um Treinador prodigioso.[VAR 0114(000B)]',
21:r'Agora vao, vocês dois!\nSigam por aqui e encontrem o altar![VAR 0114(000B)]',
22:r'O caminho até o santuário passa pelo canion.\c\nHá outros Treinadores aqui.\nEles vêm para treinar. Será um caminho difícil.[VAR 0114(000B)]',
23:r'Você também terá que ajudar, Lílian.\c\nMas, se os dois tiverem problemas sérios,\nMudsdale e eu iremos depressa até vocês.[VAR 0114(000B)]',
24:'Obrigada, Hapu. Vou dar o meu melhor![VAR 0114(0006)]',
25:r'Venha!\c\nPara seguir até o canion,\nterá que passar por mim e pela minha grande prova![VAR 0114(000B)]',
},preserved=(4,))
put(310,{
0:r'O grande canion...\nO que será que encontraremos adiante?[VAR 0114(0006)]',
1:r'E que estátua misteriosa...\nAcha que significa alguma coisa?[VAR 0114(0006)]',
2:r'Ah, sim! [VAR TRNAME(0000)]!\nAqui, pegue isto.[VAR 0114(0006)]',
3:'É um Máximo Reviver que achei no Paraíso Aether.[VAR 0114(0006)]',
4:r'Quando eu...\c\nQuando estiver pronta, vou atrás de você,\n[VAR TRNAME(0000)]. Vou alcancar você.\c\nE, quando conseguir, vou ficar forte\npara salvar minha mae e Nebby também![VAR 0114(0006)]',
5:r'Ah, sim...\nMas antes vou garantir que [VAR PKNAME(0001)]\r\n'+make_branch('NUMBRNCH',0x00FD,'esteja pronto','e os demais estejam prontos')+' para batalhar![VAR 0114(0006)]',
6:r'Estar com seus Pokémon favoritos é ainda melhor\nquando todos estao se sentindo bem![VAR 0114(0006)]',
})
put(311,{
0:r'Ufa...\nEste canion é mesmo difícil de atravessar.\c\nE você faz até o Grande Canion de Poni\nparecer fácil, [VAR TRNAME(0000)]![VAR 0114(0006)]',
1:r'Mas sabe de uma coisa?\c\nSuperei meu medo o bastante para atravessar\naté uma ponte alta como esta![VAR 0114(0006)]',
2:r'Nao vou mais ter medo de altura.\c\nDa próxima vez, vou conseguir enfrentar\naté a ponte da Trilha Mahalo![VAR 0114(0006)]',
3:r'Olhe só!\nEsta é minha prova![VAR 0114(0006)]',
4:'Ah...[VAR 0114(0006)]',
5:r'[VAR TRNAME(0000)]! Consegui!\nAtravessei até o outro lado!\c\nPassei na minha prova![VAR 0114(0006)]',
6:r'Concluí minha primeira prova!\nIncrível, nao é, [VAR TRNAME(0000)]?[VAR 0114(0006)]',
7:'Sim!',8:'Foi legal',9:'He he![VAR 0114(0006)]',
10:'Ah, nao estrague minha alegria![VAR 0114(0006)]',
11:r'Mas foi gracas a você, [VAR TRNAME(0000)]...\nSó cheguei tao longe por sua causa!\c\nMesmo assim... acho que vou descansar aqui.\c\nMinhas pernas ainda estao tremendo![VAR 0114(0006)]',
12:'[VAR PKNAME(0001)], quer descansar também?[VAR 0114(0006)]',
13:r'Nao se preocupe. Estou preparada!\c\nTenho Hiperpocoes, Reviveres\ne até muitos Éteres também.\c\nSó nao sei se trouxe Repelentes Máximos\nsuficientes para um caminho destes...[VAR 0114(0006)]',
})
put(312,{
0:r'Ah...\c\nAaah...\c\nDesculpe...\nNao sou... muito boa... em correr...[VAR 0114(0006)]',
1:'Ufa![VAR 0114(0006)]',
2:r'Parece que estamos quase no altar,\nnao é, [VAR TRNAME(0000)]...?\c\nDeixe-me cuidar de [VAR PKNAME(0001)] para você.[VAR 0114(0006)]',
3:r'Quando seus Pokémon estao cheios de energia,\num Treinador pode ir a qualquer lugar do mundo...\r\nNao parece?[VAR 0114(0006)]',
4:r'Só vou... descansar um instante.\c\nUfa. Parece que ainda tenho Repelentes Máximos.[VAR 0114(0006)]',
})
put(313,{
0:r'Mal se pode ler as letras apagadas,\nesculpidas no antigo monumento de pedra.',
1:r'“Adiante há um solo sagrado de provas.\c\n“Ninguém que nao participe de suas provas\npoderá pisar nesta terra.\c\n“Quem nao tiver coragem de vencer o Totem\nque guarda esta terra nao poderá entrar.\c\n“Mas aqueles que acreditam em seus Pokémon\ne caminham ao lado deles terao grande poder!”',
2:r'Nao há capitao à vista, mas parece que você\nestá na entrada de um local de prova...\r\nTudo pronto para encarar a prova?',
3:r'“Adiante há um solo sagrado de provas.\c\n“Ninguém que nao participe de suas provas\npoderá pisar nesta terra.\c\n“Quem nao tiver coragem de vencer o Totem\nque guarda esta terra nao poderá entrar.\c\n“Mas aqueles que acreditam em seus Pokémon\ne caminham ao lado deles terao grande poder!”',
4:r'Você ainda nao concluiu a prova!\c\nTem certeza de que quer desistir desta tentativa?',
})
put(314,{
0:r'Você sente um olhar penetrante\nque parece atravessar você... Mas de onde?',
1:'Você sente um olhar ainda mais feroz!',
})
put(315,{
0:r'Você sente o olhar mais feroz que pode imaginar\natravessando você sem descanso!',
})
put(316,{
0:'Quer pegar o Cristal Z do pedestal?',
1:'Ko-mo-ko-mo-ko-mo-o!',
2:r'Kommo-o se escondeu em algum lugar\nno fundo do vale!',
3:r'Você obteve um Cristal Z do tipo Dragao.\nO Dragonium Z é seu!',
4:'Ko-ko-mo-ko!',
5:r'O Pokémon Totem ruge de fúria!\c\nSe você avancar, é possível\nque ele ataque por trás!',
},preserved=(1,4))
put(317,{
0:r'Ah! Que ótima composicao!\c\nEu poderia pintar um quadro seu,\nvisitante de Poni![VAR 0114(0030)]',
1:r'Acho que nao me apresentei.\nSou Mina, a capita.[VAR 0114(0012)]',
2:r'Quer dizer, mais ou menos.\c\nNa verdade, só ando por ai fazendo minha arte.\nNao tenho uma prova de verdade nem nada...[VAR 0114(0012)]',
3:'Mas o Grande Canion de Poni é uma maravilha, né?[VAR 0114(0012)]',
4:r'Depois de passar por aqui, dá para entender\npor que aquele garoto, Ilima,\r\ncriou a prova dele daquele jeito, né?[VAR 0114(0012)]',
5:r'Ah, é. Aaah, é.\nTome, uma lembranca do nosso encontro.[VAR 0114(0012)]',
6:r'É o Fairium Z.\nMostre seu Poder Z![VAR 0114(0012)]',
7:r'Sou capita e tudo mais,\nentao preciso pensar numa prova.\c\nTalvez envolva pintar quadros\ne colher flores...\r\nUma prova assim poderia ser legal, né?[VAR 0114(0012)]',
8:r'Entao até mais!\nAlola, alola![VAR 0114(0012)]',
})
put(318,{
0:'[VAR TRNAME(0000)]![VAR 0114(0006)]',
1:r'Nossa história diz que a prova do Grande Canion\nde Poni foi a primeira de todas.[VAR 0114(000B)]',
2:r'Você foi muito bem ao concluí-la,\ncomo eu esperava, [VAR TRNAME(0000)]![VAR 0114(000B)]',
3:r'Agora passou nas sete provas\ndo desafio das ilhas de Alola! Que maravilha!\c\nVocê superou seus limites\ne se tornou um grande Treinador, nao é?\c\nE '+make_branch('GENDBR',0x00FF,'ele','ela')+r' nao teria conseguido sem você,\n[VAR PKNAME(0001)]! Vou curar você rapidinho![VAR 0114(0006)]',
4:r'Olhe só para vocês dois.\nAcho que isto pode dar certo.[VAR 0114(000B)]',
5:'Nao, tenho certeza de que vai![VAR 0114(000B)]',
6:r'A Flauta do Sol... e a Flauta da Lua.\nSe tocarmos as duas juntas...[VAR 0114(0006)]',
7:'Vamos, [VAR TRNAME(0000)]![VAR 0114(0006)]',
8:r'Sabe... pais também sao pessoas.\nE seus filhos também.\c\nAmbos deveriam poder dizer um ao outro\no que sentem.[VAR 0114(000B)]',
9:'Ni-hiiiiii!',
},preserved=(0,9))
put(319,{
2:'Sinto o grande poder do sol...[VAR 0114(0006)]',
3:'Sinto o grande poder da lua...[VAR 0114(0006)]',
4:r'Nebby...\c\nVou fazer minha mae cair em si antes\nde mandar você de volta ao seu mundo![VAR 0114(0006)]',
5:r'Vou fazer ela me ouvir...\nVou dizer o que sinto!\r\nMesmo nao sendo Treinadora, posso fazer isso![VAR 0114(0006)]',
6:r'A Flauta da Lua...\c\nParece que foi feita para caber na minha mao.\nAcho que consigo tocar...[VAR 0114(0006)]',
7:r'A Flauta do Sol...\c\nParece que foi feita para caber na minha mao.\nAcho que consigo tocar...[VAR 0114(0006)]',
13:'[VAR TRNAME(0000)], fique ali.[VAR 0114(0006)]',
})
put(320,{
0:'Vai tocar a Flauta do Sol?[VAR 0114(0006)]',
1:'Vai tocar a Flauta da Lua?[VAR 0114(0006)]',
2:'Acho que devemos esperar o sol nascer.[VAR 0114(0006)]',
3:'Acho que devemos esperar a lua nascer.[VAR 0114(0006)]',
})
