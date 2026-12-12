"""Individual translation: Pokefinder introduction and first Skull encounter."""
from story_batch import put, make_branch

put(76,{
0:r'Oi, moca. É verdade que quem tem uma Rotom Dex\nganha um presente especial?[VAR 0114(0007)]',
1:r'Nossa, as notícias chegam rápido até você!\c\nQuase ninguém tem uma Rotom Dex, mas é verdade\nque temos um item especial para usar com ela.\c\nÉ o nosso [VAR COLOR(0001)]Pokévisor[VAR COLOR(0000)]! Aqui está!',
2:'Demais![VAR 0114(0007)]',
3:r'Nao é demais, [VAR TRNAME(0000)]?\nVocê ganhou um Pokévisor![VAR 0114(0007)]',
4:'Mas, assim... o que é um Pokévisor?[VAR 0114(0007)]',
5:r'O Pokévisor é uma ferramenta para\ntirar fotos de Pokémon.\c\nO Rotom também vai indicar os lugares\nonde você pode fotografar.\c\nVou ler o manual de instrucoes para você.\c\n“Toque no Rotom ou aperte [U+E005].”\nÉ, só diz isso. Bem simples, nao é?',
6:r'Cara, essa Rotom Dex é demais!\c\nÉ como ter mais um parceiro, [VAR TRNAME(0000)]!\nAlém do seu parceiro Pokémon, é claro![VAR 0114(0007)]',
7:r'Ah, mas já que tem um Rotom lá dentro...\né um parceiro Pokémon mesmo, né?\c\nDe qualquer jeito, você tem muita sorte.\nTe vejo lá fora quando terminar aqui![VAR 0114(0007)]',
8:r'As fotos de Pokémon que você pode\ntirar com o Pokévisor...\c\nSao tao fofas que nao dá para resistir!',
})
put(77,{
0:r'Ah, [VAR TRNAME(0000)]...\nMe diga, você escolhe todas as suas roupas?[VAR 0114(0006)]',
1:'Claro que sim',2:'Minha mae escolhe',
3:r'Claro...\nÉ o que a maioria faz, nao é...[VAR 0114(0006)]',
4:r'Ah, entao sua mae deve ter muito bom gosto.\nAdoro o jeito como você se veste.[VAR 0114(0006)]',
5:r'Eu... sempre usei apenas as roupas\nque minha mae queria que eu usasse.\c\nNem sei direito que tipo de roupa\nficaria bem em mim...[VAR 0114(0006)]',
6:r'Ah! Mas nao foi por isso que chamei você.\nQueria dar '+make_branch('GENDBR',0xFF,'isto','isto')+r' a você, [VAR TRNAME(0000)].\c\nRecebi '+make_branch('GENDBR',0xFF,'este item','estes itens')+r' na loja de roupas daqui.[VAR 0114(0006)]',
7:r'Nem comprei nada, mas disseram que eu era\na cliente número 99.999 a visitar a loja...\c\nMas já tenho '+make_branch('GENDBR',0xFF,'um igual','um conjunto igual')+r'. Entao pensei\nque talvez você... quisesse ficar com '+make_branch('GENDBR',0xFF,'ele','eles')+r'?[VAR 0114(0006)]',
8:r'Parece que agora temos algo em comum,\nnao é, [VAR TRNAME(0000)]? He, he...[VAR 0114(0006)]',
})
put(78,{
0:'Ei, Treinador. Olha só o que você tem!',
1:r'Que sorte a sua! Já que você tem um Pokévisor,\nvou dar uma dica.',
2:r'Viu aquela rachadura no muro?\nAli é um ponto de fotos.',
3:r'Olha só! Seu Rotom também está tentando\navisar você! Dê um toque nele!',
4:r'Você nao pode deixar uma chance dessas passar!\nVamos, ligue esse Pokévisor!',
5:r'Conseguiu uma foto boa?\c\nOuvi dizer que é melhor tentar fotografar\nos Pokémon de frente, sabia?',
6:r'Se quiser saber mais sobre o Pokévisor,\né só continuar tirando muitas fotos!',
})
put(79,{
0:r'[VAR TRNAME(0000)], Hau...\nVocês visitaram o centro de turismo? Como foi?[VAR 0114(0006)]',
1:r'Melhoramos a Rotom Dex d'+make_branch('GENDBR',0xFF,'ele','ela')+r'!\nAgora ela também tira fotos![VAR 0114(0007)]',
2:'Que ajudante maravilhoso você é, Rotom![VAR 0114(0006)]',
3:'*flash*',4:'Hã?[VAR 0114(0006)]',
5:r'Ahahaha!\nPra que foi isso, Rotom?\c\nGuarda esse danadinho na Bolsa,\n[VAR TRNAME(0000)], e vem comigo!\c\nJá enchemos os olhos...\nAgora é hora de encher a barriga![VAR 0114(0007)]',
6:r'Talvez o Rotom só queira mostrar sua nova\nfuncao de camera e tirar mais fotos...\c\nJá pensou em experimentar?\c\nAcho que vou passar na loja de roupas\ne fazer umas compras também...[VAR 0114(0006)]',
},preserved=(3,))
put(80,{
0:r'Vi aqueles cabeças-ocas da [VAR COLOR(0001)]Equipe Skull[VAR COLOR(0000)]\nrondando a marina de novo.\r\nAvisei o capitao, é claro.',
1:r'É nisso que dá essa juventude ter\ntanto tempo livre e nada para fazer!',
2:r'Que bando de arruaceiros inúteis!\c\nSó fazem obrigar os Treinadores a batalhar\ne tentar roubar os Pokémon dos outros!',
3:r'Ouvi dizer que vivem tentando entrar\nno local da prova para roubar Pokémon e vender...\r\ne que nunca conseguem!',
})
put(81,{
0:r'Ei, ei, ei, presta atencao!\c\nSeja a hora, seja o lugar,\na Equipe Skull nao vai te cumprimentar![VAR 0114(0030)]',
1:r'Entao, capitao, passa logo os Pokémon.[VAR 0114(0033)]',
2:r'Saudacoes. Sou eu, o capitao Ilima.[VAR 0114(000C)]',
3:r'Ah! Você, da Escola de Treinadores!\nJá chegou a Hau’oli, hein?[VAR 0114(000C)]',
4:r'Qual é?! Quer bancar o durao? Aqui só tem\nosso duro de roer, parceiro![VAR 0114(0031)]',
5:'Bora dar um jeito nesses otários.[VAR 0114(0032)]',
6:'Ora, ora... Que medo...[VAR 0114(000C)]',
7:r'Só ladroes roubam os Pokémon dos outros.\nNao vou aceitar isso.\c\n[VAR TRNAME(0000)], nao é?\nPeco que cuide daquele ali.\r\nEu me livro deste aqui.[VAR 0114(000C)]',
10:r'Olha só como eu viro esse jogo\ncom minhas habilidades Pokémon![VAR 0114(0032)]',
11:'Nao vale! Eu tava jogando outro jogo![VAR 0114(0032)]',
12:r'Bora sair desse porto, mano! Ninguém\nprecisa saber disso!\c\nA gente nem queria seus Pokémon\nsem graca mesmo, Ilima![VAR 0114(0031)]',
13:'De novo? Ora, ora... Que medo...[VAR 0114(000C)]',
})
put(82,{
0:r'Meus agradecimentos a você e seus Pokémon.\c\nQue tal eu curar sua equipe como\nforma de gratidao?[VAR 0114(000C)]',
1:r'Confesso que você despertou minha curiosidade\ndesde que vi você na Escola de Treinadores...\c\nO professor Kukui trouxe você, e você\ne seus Pokémon pareceram vencer nossa\r\nprofessora com tanta facilidade!\c\nPois bem! Deixe-me ver se você já pode\nencarar minha prova![VAR 0114(000C)]',
2:r'Contemple os magníficos Pokémon\ndo inigualável capitao Ilima![VAR 0114(000C)]',
3:r'Muito bem!\nVou esperar até você poder me enfrentar.[VAR 0114(000C)]',
4:r'Você... ou melhor, você e seus Pokémon\nformam uma equipe muito interessante![VAR 0114(000C)]',
5:r'Espero que vá à Caverna Verdant\ne tente a prova... a [VAR COLOR(0001)]prova de Ilima[VAR COLOR(0000)]!\c\nVocê chega lá pela Rota 2...\nSua Rotom Dex vai mostrar o caminho.[VAR 0114(000C)]',
6:'Despeco-me com um Alola![VAR 0114(000C)]',
})
put(83,{
0:r'Ah! Espere por mim, [VAR TRNAME(0000)]![VAR 0114(0006)]',
1:r'Ah, que bom ver um rosto conhecido.\nEu sempre me perco tao depressa...\c\nNao entendo as ruas daqui...\nNem consigo comprar minhas próprias roupas...[VAR 0114(0006)]',
2:r'Mas você...\c\nVai enfrentar sua primeira prova?\nVai à Caverna Verdant?[VAR 0114(0006)]',
3:'Pew!',
4:r'Uma vez, li em um livro antigo que\no desafio das ilhas era uma jornada\r\npara provar seu valor e ganhar forca\r\npara enfrentar as divindades guardias de Alola.\c\nComo Tapu Koko...\c\nO pessoal da Vila Iki disse que Tapu Koko\nadora batalhas Pokémon, nao foi?[VAR 0114(0006)]',
5:r'Se encontrássemos Tapu Koko de novo, será que\ndescobriríamos por que ele salvou\r\nvocê e Nebulino naquele dia, [VAR TRNAME(0000)]?[VAR 0114(0006)]',
6:'Pew?',
7:r'[VAR TRNAME(0000)]...\c\nBoa sorte na primeira prova.\nEstarei torcendo por você.[VAR 0114(0006)]',
},preserved=(3,6))
