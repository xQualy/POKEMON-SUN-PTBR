from story_batch import put
from text_codec import make_branch

g=lambda m,f:make_branch('GENDBR',0x00ff,m,f)

put(541,{
0:r'É uma pintura de uma paisagem famosa\nda regiao de Kalos.',
})

put(542,{
0:r'Dá para ver seu proprio rosto refletido\nna superfície bem polida do troféu.',
1:r'... ... ...\n... ... ...\c\nÉ firme o bastante, e os lençois\nbranquinhos dão uma sensação limpa e gostosa.',
})

put(543,{
0:r'Há uma foto exposta.\c\nUm velho sorridente segura uma Fruta\ne abraça uma senhora idosa pelo ombro.',
1:'Kew kew!',2:'Ti ti!',3:'Flap!',4:'Brrr brrr!',5:'O Delibird tirou de algum lugar um Reviver!',
6:'De de?',
},preserved=(1,2,3,4,6))

put(544,{
0:r'Antes do teste, provavelmente vale\nse preparar uma ultima vez em Paniola!\c\nMas onde ficar pronto para enfrentar\na Rota 4 e chegar até a Cidade Paniola?',
1:r'Espaço... Como volto para a Cidade Paniola?\nÉ descendo pela Rota 4? Ou... hum...',
2:r'Tome, querido. Receba este doce\nde mim. Você pode dar para seu Pokémon.',
3:r'Os Pokémon que comerem um Doce Raro\nficarao tao chocados com o sabor\nque vao subir de nivel!',
4:r'Deseja saber qual item é bom\npara seu Pokémon segurar?\r\nSe estiver em dúvida, uma Fruta Sitrus\né uma escolha segura.',
5:r'A Ilha Akala tem tres capitães.\c\nCada um é especialista em um tipo diferente:\nAgua, Fogo e Planta.',
6:r'Dizem que as dancas tradicionais de Alola\nexpressam gratidão.\c\nTalvez os movimentos usados com os Poderes Z\ntenham o mesmo sentido de expressar algo.',
7:r'Alola!\c\nÉ engraçado Alola ser o nome da regiao\ne também o modo como a gente diz oi?',
8:r'O que é isso? Você tem um Rotom Dex!\c\nEntão deve estar se divertindo no Festival Plaza,\nao menos é o que espero.\c\nSe ainda nao tentou, abra o menu X\ncom o Botao X e toque no opcao\r\nque diz Festival Plaza!',
9:r'Alola está cheia de azul!\nCéus azuis, mares azuis... É só azul!',
10:r'Desculpe, mas meu Stoutland é muito atento\ne gosta de olhar embaixo de cada pedra!\c\nPoderia seguir por outra rota ate olharmos\ntodos os itens escondidos daqui?',
11:'Mrrr...mrrr!',
14:r'Desculpe, mas meu Stoutland é muito atento\ne gosta de olhar embaixo de cada pedra!\c\nNós dois vamos continuar ate descobrir\r\ntodos os itens entre aqui e o Grande Resort Hano.',
15:'Mrrr...mrrr!',
18:'Burnet Building',
19:r'O sol de dia, a lua de noite...\nEu amo cada um na sua vez... ♪\c\nLuz do sol ao meio-dia e luz das ruas à noite...\nBeijam minha pele e eu sinto saudade... ♪',
20:r'Há mais um hotel em Akala, '+g('Sr.','Sra.')+r'.\c\nDeixo que seus gostos refinados julguem\nqual dos dois oferece mais encantos.\c\nEu prefiro o Hotel Tide Song. Entrevistaram-me\npara trabalhar no outro lugar e me rejeitaram.',
21:r'Hmm. Talvez os Pokémon que trouxeram\nde volta de Kanto tenham aumentado em Alola?',
22:r'Muitos Treinadores que viajaram por Kanto\ne Johto ha muito tempo se reuniram\r\npara formar esta cidade, hoje conhecida como Heahea.',
23:r'Minha tarefa é passear com os Pokémon\ndos hospedes do hotel, '+g('Sr.','Sra.')+r'.',
24:'Row! Row!',
25:r'Como fã de tuneis, preciso descobrir as\ndiferencas entre a Toca Diglett de Kanto\r\naté o Túnel Diglett de Alola!\c\nO Túnel Diglett fica logo depois daquela placa!',
},preserved=(11,15,24))

put(545,{
0:r'Nossa! A loja da Olivia é bem mais elegante\ndo que eu imaginava.\c\nEu sei que ela é kahuna da ilha e tudo, mas\nela parece uma pessoa tao normal, sabe?',
2:r'Hmm! Nao entendo muito desses produtos\nestrangeiros, mas são bem divertidos de olhar.\c\nE nao tive dificuldade para reconhecer as pedras\ne os Fosseis na loja da senhora Olivia!',
3:r'A kahuna Olivia usa Pokémon do tipo Pedra.\c\nÉ bem impressionante, quando se pensa nisso.\nOs tipos Pedra têm muitas fraquezas.\c\nEla é realmente especial por conseguir mostrar\numa forca dessas usando um tipo\r\ncom tantas desvantagens!',
4:r'Do lado oposto da cidade ficam a Colina Memorial\ne as Ruínas da Vida.\c\nAli dá para sentir a presença dos antigos reis\nde Alola.',
8:'Alola, morador de Heahea!',
9:'Pika pika!',10:'Pikapikapi!',11:'Chaaa! ♪',
12:r'Olhe só quantos Pikachu!\nÉ como um mar de Pikachu!\c\nEstou tão feliz que acho que vou lhe dar\neste Pikanium Z!',
13:r'Volte para falar comigo depois que ensinar\na seu Pokémon o golpe Investida Trovão.\c\nLembre-se: um Pikachu com Poder Z\ncom certeza será um Pikachu feliz!',
},preserved=(9,10,11))

put(546,{
0:r'Você pode nao virar da realeza, mas pode\nse sentir assim participando da Batalha Real\r\nno Domo da Batalha Real!',
1:r'É possível perceber muito da natureza de uma\npessoa pela maneira como lança suas Pokébolas.',
2:r'Sabe de uma coisa? Vencemos na Batalha Real.\nÉ, eu e meu parceiro aqui.',
3:'Slow!',
4:r'A capita Mallow também é uma cozinheira incrível.\c\nPrincipalmente aquele Especial de Mallow...\nÉ como uma explosao de sabor na boca!',
5:r'Sabe que existem Pokémon que adoram comer\no chamado “lixo” que os humanos jogam fora?\c\nIsso prova que o valor de uma coisa depende\nmesmo do ponto de vista, nao é?',
6:r'A Batalha Real...\c\nÉ uma imitacao criada pelos Treinadores, baseada\nnas batalhas que os quatro guardioes das ilhas\r\ncostumam travar para decidir quem é\r\no mais forte.',
7:r'Oricorio é tão fofo quando bicam as flores\npara beber seu néctar!\c\nMas, em batalha, o golpe Bicada Voraz permite\nque seu Pokémon coma a Fruta que o alvo\r\nestiver segurando.',
8:r'Quando consegue uma vara de pescar pela\nprimeira vez, você nao vê a hora de ir à praia\r\ne procurar por Pokémon, nao é?\c\nÉ incrível como um simples item pode\nmudar completamente sua vida.',
11:'Champ! ♪',
12:r'Você precisa dirigir com cuidado e ficar atento\naos Pokémon que podem surgir de repente.',
13:r'Uau! Um Treinador!\nVai participar de uma Batalha Real?!',
14:r'Dá para ver o Código QR de qualquer Pokémon\nque você tenha capturado na sua Pokédex.\nSabia?',
15:'Qrrr!',
16:'He he he... ♪',
18:r'Olhe essa Pulseira Z brilhando no pulso\nesquerdo! É um item de invejar, com certeza.\r\nNao consigo deixar de admirar quem usa uma!',
19:r'E fiz... zero agachamentos!',
20:'Kraaa!',
21:r'Quando um Pokémon tem a Habilidade Tenacidade,\no Ataque dele aumenta em 50% quando fica\r\ncom uma condicao negativa de status.\c\nÀs vezes algo ruim pode deixar você mais forte.\nSer ruim pode ser bom, né?',
},preserved=(3,11,15,16,20))
