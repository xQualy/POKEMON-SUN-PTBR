"""Individual translation: Kiawe trial and Dimensional Research Lab."""
from story_batch import put,make_branch
put(146,{
15:r'Parece que você deu um passo maior\nque a perna na minha prova, hein?[VAR 0114(000E)]',
16:r'É verdade que a Selva Lush tem Pokémon fortes.\c\nLembre-se: golpes de Fogo e Voador\nsao supereficazes contra Inseto e Planta.\c\nAgora volte lá e dê o seu melhor![VAR 0114(000E)]',
17:r'O Totem da Selva Lush é forte mesmo.\nLurantis é um oponente complicado.\c\nLembre-se: golpes de Fogo e Voador\nsao supereficazes contra Inseto e Planta.\c\nE nao esqueca de levar em conta\nos efeitos do clima!\c\nSob sol forte, alguns Pokémon de Planta\npodem recuperar PS ou usar golpes poderosos\r\nquando você menos espera![VAR 0114(000E)]',
18:'Muito bem, aqui na Selva Lush...[VAR 0114(000E)]',
})
put(148,{
0:'Sou Kiawe.[VAR 0114(000F)]',
1:r'Marowak e eu estudamos as dancas antigas\nque passam de geracao em geracao\r\naqui em Alola.[VAR 0114(000F)]',
2:r'A prova de Kiawe...\c\nVocê verá que ela é um pouco diferente\ndas provas que enfrentou até agora.\r\nMas, é claro, você vai tentar, certo?[VAR 0114(000F)]',
3:'Claro!',4:'Agora nao',
5:r'Bem, [VAR TRNAME(0000)], parece\nque você falhou na minha prova.[VAR 0114(000F)]',
6:r'Vários Pokémon aparecem na minha prova,\ne você vai batalhar contra eles.\c\nObservar a danca com atencao permite\nevitar batalhas desnecessárias. Lembre-se\r\nde que essa é uma forma de encarar a prova.[VAR 0114(000F)]',
7:r'A Pokémon Totem Salazzle é Venenoso e Fogo,\npor isso é vulnerável a golpes do tipo Água.\c\nEla também usa Tormento para impedir\nque seu Pokémon repita um golpe em sequencia.\c\nBoa sorte. Conto com você.[VAR 0114(000F)]',
})
put(149,{
0:r'Minha prova testa seu poder de observacao!\nHaverá uma danca... e depois outra.\c\nSua tarefa é descobrir\na diferenca entre elas.\c\nComecem![VAR 0114(000F)]',
1:'Observe com atencao e memorize esta danca.[VAR 0114(000F)]',
2:'O que mudou em relacao à danca anterior?[VAR 0114(000F)]',
3:'O Marowak da direita',4:'O Marowak do meio',5:'O Marowak da esquerda',6:'Mostre de novo!',
7:r'M-mas como?!\c\nFoi realmente espetacular!\nE, para completar o espetáculo...\c\nVenha, Marowak![VAR 0114(000F)]',
8:'Wa-wak!',
9:r'Marowak ficou tao feliz com a resposta certa\nque precisou batalhar com você![VAR 0114(000F)]',
10:r'Impressionante!\nÉ impressionante o quanto você errou!\c\nVenha, Marowak![VAR 0114(000F)]',
11:'Wa-wak!',
12:r'Quando você erra, meus Marowak ficam\ntao furiosos que nao resistem a atacar.\c\nObserve de novo, com atencao desta vez![VAR 0114(000F)]',
},preserved=(8,11))
put(150,{
0:'Vamos à segunda danca![VAR 0114(000F)]',
1:'Observe com atencao e memorize esta danca.[VAR 0114(000F)]',
2:'O que mudou em relacao à danca anterior?[VAR 0114(000F)]',
3:'O Marowak da direita',4:'O Marowak do meio',5:'O Marowak da esquerda',6:'O Montanhista',7:'Mostre de novo!',
8:r'M-mas como?!\c\nFoi realmente espetacular!\nE, para completar o espetáculo...\c\nVenha, meu caro Montanhista![VAR 0114(000F)]',
9:'Alola!',
10:r'Meu amigo Montanhista ficou tao feliz\ncom a resposta certa que precisou batalhar![VAR 0114(000F)]',
11:r'Impressionante!\nÉ impressionante o quanto você errou!\c\nVenha, Marowak![VAR 0114(000F)]',
12:'Wa-wak!',
13:r'Quando você erra, meus Marowak ficam\ntao furiosos que nao resistem a atacar.\c\nObserve de novo, com atencao desta vez![VAR 0114(000F)]',
},preserved=(9,12))
put(151,{
0:'Já passamos da metade! Vamos à terceira danca![VAR 0114(000F)]',
1:'Observe com atencao e memorize esta danca.[VAR 0114(000F)]',
2:'O que mudou em relacao à danca anterior?[VAR 0114(000F)]',
3:'O Marowak da direita',4:'O Marowak do meio',5:'O Marowak da esquerda',6:'O Montanhista',7:'Pikachu',8:'Mostre de novo!',
9:r'M-mas como?!\c\nVenha, meu caro Montanhista![VAR 0114(000F)]',
10:'Alola!',
11:r'Quando você erra, meu Montanhista fica\ntao furioso que nao resiste a atacar.\c\nObserve de novo, com atencao desta vez![VAR 0114(000F)]',
12:r'M-mas como?!\c\nVenha, Marowak![VAR 0114(000F)]',13:'Wa-wak!',
14:r'Quando você erra, meus Marowak ficam\ntao furiosos que nao resistem a atacar.\c\nObserve de novo, com atencao desta vez![VAR 0114(000F)]',
15:r'M-mas como?!\c\nVenha, meu bom Pikachu![VAR 0114(000F)]',16:'Pika-la!',
17:r'Pikachu ficou tao feliz com a resposta certa\nque precisou batalhar com você![VAR 0114(000F)]',
},preserved=(7,10,13,16))
put(152,{
0:'Vamos... à última danca![VAR 0114(000F)]',
1:'Observe com atencao e memorize esta danca.[VAR 0114(000F)]',
2:'O que mudou em relacao à danca anterior?[VAR 0114(000F)]',
3:'O Pokémon Totem',4:'O Pokémon preto',5:'O Pokémon novo',6:'O Pokémon suspeito',7:'Mostre de novo!',
8:r'M-mas como?!\c\nFoi realmente espetacular!\nE, para completar o espetáculo...\c\nVenha, Pokémon Totem![VAR 0114(000F)]',
9:'Salaaa!',
10:r'Salazzle, a Pokémon Totem\ndo parque do vulcao, apareceu!',
},preserved=(9,))
put(153,{
0:r'Uau!\c\nE-espetacular!\c\nCom sua observacao apurada, você percebeu\naté as pequenas diferencas nas dancas!\c\nE derrotou o Pokémon Totem\ncom tanta facilidade![VAR 0114(000F)]',
1:r'O Pokémon Totem tinha um Firium Z.\nAgora ele é seu.[VAR 0114(000F)]',
2:'É assim que se usa o Poder Z do tipo Fogo![VAR 0114(000F)]',
3:'Obrigado, meu querido Marowak![VAR 0114(000F)]',
4:r'Tome isto para quando encontrar\num Pokémon que queira ter como companheiro![VAR 0114(000F)]',
5:r'E tem mais!\c\nAgora pode usar a Pokémontaria Charizard.\c\nCharizard emprestará sua forca para levar\nvocê num instante a qualquer lugar\r\nonde já tenha estado.[VAR 0114(000F)]',
6:'Charizard foi registrado no Pager de Montaria!',
7:r'O Firium Z... Mostre-o ao Guia de Prova\nperto da barreira do capitao,\r\nno sopé da montanha.\c\nÉ hora de voltarmos à nossa danca.\nOs sentimentos do povo de Alola e de nossos\r\nPokémon, a verdadeira natureza do Poder Z...\c\nAs respostas estao na danca!\nPor isso, precisamos continuar dancando![VAR 0114(000F)]',
})
put(154,{
0:'Você ai![VAR 0114(0030)]',
1:r'Ah, com licenca! Sou um cientista.\nMeu nome é Colress.\c\nO tema da minha pesquisa é:\n“Despertar o potencial dos Pokémon”.\c\nO que desperta o poder dos Pokémon é...[VAR 0114(002B)]',
2:r'Acredito que seja o laco\nque compartilham com seus Treinadores![VAR 0114(002B)]',
3:r'Por isso, pessoas como você\nchamam minha atencao...\c\nTreinadores ligados aos seus Pokémon\npelo poder da Pulseira Z![VAR 0114(002B)]',
4:r'Pensando bem, nem perguntei seu nome.\c\n...[VAR 0114(002B)]',
8:r'Poder Z...\c\nSerá o verdadeiro potencial que procuro?\nSerá superior ao Mega Anel?\c\nParece que há ilhas desabitadas para Pokémon\naqui em Alola, chamadas [VAR COLOR(0001)]Poké Pelago[VAR COLOR(0000)].\c\nAlola é fascinante! Acho que vou\nficar aqui por algum tempo![VAR 0114(002B)]',
9:r'Bem, [VAR TRNAME(0000)], espero\nver você novamente algum dia.[VAR 0114(002B)]',
10:r'[VAR TRNAME(0000)], é isso?\nVou lembrar do seu nome.\c\nPara celebrar nosso encontro,\ndeixe-me dar uma MT a você.[VAR 0114(002B)]',
11:r'Se aproveitar bem Ataque de Chamas,\npoderá fazer uma ótima batalha contra o Totem\r\nda próxima prova... a prova da Selva Lush.[VAR 0114(002B)]',
})
put(155,{
0:r'Uhu! Que cheirinho bom é esse chegando aqui?!\nSerá um delicioso Especial de Mallow?[VAR 0114(0005)]',
1:r'Soube que concluiu a prova de Mallow, hein?\nEntao tenho um presente pra você!\c\nEssa MT é Golpe Certeiro,\num golpe que nunca erra![VAR 0114(0005)]',
2:r'Muitas descobertas e novas experiências\nvao deixar sua aventura ainda mais especial![VAR 0114(0005)]',
3:r'Tem um lugar que quero que você visite\ndurante o desafio das ilhas.\c\nO Laboratório de Pesquisa Dimensional!\nVamos até lá com Velocidade Extrema![VAR 0114(0005)]',
})
put(156,{
0:r'E ai, [VAR TRNAME(0000)]! Acho que devo\ndar os parabéns por concluir as três\r\nprovas da Ilha Akala... Parabéns!\c\nParece que chegou a hora de encarar\na grande prova da kahuna Olivia![VAR 0114(0005)]',
1:r'Olivia é especialista em Pokémon do tipo Pedra.\nSeria bom capturar uns Pokémon de Planta\r\nna Selva Lush pra sua equipe.[VAR 0114(0005)]',
2:r'Quando quiser encarar a grande prova,\nvenha ao Laboratório de Pesquisa Dimensional!\c\nFica depois da Rota 6. Mas, se precisar\nde ajuda, é só perguntar pro Rotom![VAR 0114(0005)]',
})
put(157,{
0:r'Ei, [VAR TRNAME(0000)]! E ai!\nSabia que tinha ouvido seus passos![VAR 0114(0007)]',
1:r'Acabei de concluir a prova de Mallow, sabia?\c\nUfa! Aquele Especial de Mallow\nera quase bom de dar água na boca, né?[VAR 0114(0007)]',
2:r'Vai ao Laboratório de Pesquisa Dimensional?\nÉ só seguir em frente por ali.\r\nTalvez eu te encontre lá depois![VAR 0114(0007)]',
})
put(158,{
1:r'Vai, Nebby!\nUse... use Borrifada![VAR 0114(0006)]',2:'Pew?',
3:r'He, he...\nSó estava fingindo ser [VAR TRNAME(0000)].[VAR 0114(0006)]',
4:r'Você... sempre acabava se machucando,\nNebby.\c\nPor isso, nunca gostei muito dos Treinadores\nPokémon, nem pensei em me tornar uma.\c\nMas, quando vejo [VAR TRNAME(0000)] e Hau...\c\nÉ como se tivessem aberto uma porta\nque eu sempre achei estar fechada...\r\nE seguissem por ela direto para o futuro...\r\nIsso parece... tao incrível...[VAR 0114(0006)]',
5:'Pew?',6:'Ah![VAR 0114(0006)]',
7:r'Hum, ah, [VAR TRNAME(0000)]. Olá.\nParece que faz tempo que nao nos vemos.\c\nSa-sabia que há um laboratório\nque estuda as dimensoes aqui?\c\nE o professor está esperando você![VAR 0114(0006)]',
8:r'Como... como foram suas provas?\nDeve ser uma provacao fazer três seguidas.[VAR 0114(0006)]',
9:'Foi tranquilo',10:'Foi bem difícil',
11:r'Nossa, sério? Nao teve nenhuma dificuldade\npara enfrentar as três provas de Akala?\c\nAcho que isso explica...\c\nQuero dizer, por que você parece tao feliz\ne em sintonia com [VAR PKNAME(0001)].[VAR 0114(0006)]',
12:r'Eu imagino...\nMas, mesmo assim, você passou pelas três!\c\nAcho que isso explica...\c\nQuero dizer, por que você parece tao feliz\ne em sintonia com [VAR PKNAME(0001)].[VAR 0114(0006)]',
},preserved=(2,5))
put(159,{
0:'Oi, amor![VAR 0114(0005)]',1:'Ah, oi![VAR 0114(0030)]',
2:r'Esta é a professora Burnet.\c\nEla dirige o Laboratório de Pesquisa Dimensional...\c\nE também é minha esposa![VAR 0114(0005)]',
3:r'Você é [VAR TRNAME(0000)], certo?\nLílian me falou de você.\c\nDisse que você é alguém com quem se pode contar.[VAR 0114(001B)]',
4:r'Há três meses...\c\nEncontrei Lílian caída numa praia.\c\nCosmog estava na bolsa, também inconsciente.[VAR 0114(001B)]',
5:r'Hum?\nO Hau nao veio hoje?[VAR 0114(001B)]',
6:r'Hau? Ele anda cuidando das coisas dele.\c\nMas um dia vai ser dos grandes... Pode\naté virar um kahuna, seguindo\r\nos passos do velho Hala![VAR 0114(0005)]',
7:'Você acha mesmo?![VAR 0114(0007)]',
8:r'Opa!\c\nBom, acho, sim.[VAR 0114(0005)]',
9:r'Que bom ver você de novo, Hau!\nFaz tempo que nao nos vemos.[VAR 0114(001B)]',
10:r'Bom, trouxe [VAR TRNAME(0000)] aqui\nporque queria que contasse pra '+make_branch('GENDBR',0,'ele','ela')+r' sobre alguns\r\ndos fenomenos misteriosos de Alola.[VAR 0114(0005)]',
11:r'Será um prazer!\c\nOs mistérios de Alola, hein?\nEntao só pode estar falando da...[VAR 0114(001B)]',
12:'[VAR COLOR(0001)]Ultrafenda[VAR COLOR(0000)]![VAR 0114(001B)]',
13:r'É muito raro, mas às vezes um buraco\nse abre no céu de Alola.\c\nEssa fenda parece levar a uma dimensao\ndiferente e desconhecida.[VAR 0114(001B)]',
14:r'A ideia de que existe uma dimensao misteriosa\nvem das lendas que contam sobre Pokémon\r\ntemíveis surgindo da Ultrafenda.\r\nÉ por isso que as pessoas acreditam.[VAR 0114(001B)]',
15:'Pew...',
16:r'É uma evidência muito fraca, mas nao posso ignorar.\c\nA própria Pokédex já traz muitas evidências\nda existência de outras\r\ndimensoes, nao é?[VAR 0114(001B)]',
17:'Pokémon temíveis...?[VAR 0114(0007)]',
18:r'Até Pokémon selvagens comuns às vezes\natacam pessoas, certo?\c\nMas os Pokémon que saíram da Ultrafenda\nforam muito além disso.[VAR 0114(001B)]',
19:r'Eram chamados de Ultracriaturas...\nE eram temidos.\c\nSegundo as histórias, as divindades\nguardias das ilhas lutaram\r\ndesesperadamente contra eles.[VAR 0114(001B)]',
20:r'Mas, como eu disse, sao lendas e histórias do povo.\nÉ difícil saber quanto disso é verdade.[VAR 0114(001B)]',
21:r'Eu ficaria muito feliz se, estudando\nas perturbacoes dimensionais, conseguisse\r\ndesvendar os mistérios da Ultrafenda![VAR 0114(001B)]',
22:r'Registramos em livros várias relacoes\nconhecidas entre Pokémon e outras dimensoes.\r\nVocê pode encontrá-los na estante\r\naqui do laboratório.[VAR 0114(001B)]',
},preserved=(15,))
put(160,{
0:r'Quer saber o que aconteceu\nhá três meses?\c\nBem, eu queria saber mais sobre Nebby...\c\nQuer dizer, sobre Cosmog.\c\nEntao decidi falar com a professora Burnet.\c\nMas me perdi no caminho... Fiquei andando\nsem rumo até desmaiar na praia...[VAR 0114(0006)]',
1:r'Ela passou a noite inteira ouvindo minha\nhistória. Depois, pediu ao marido,\r\no professor Kukui, que me emprestasse o sótao...\c\nE pediu que ele me ajudasse a investigar\na origem de Nebby.\c\nA professora Burnet tem sido tao gentil.\nEla continua me ajudando a encontrar um jeito\r\nde levar Nebby de volta para casa...[VAR 0114(0006)]',
2:'Ela tem sido... como uma mae de verdade para mim.[VAR 0114(0006)]',
})
