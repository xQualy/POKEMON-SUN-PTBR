from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
entries(5,r'''
0 Boas-vindas à Cafeteria do Centro Pokémon!\nAgora sao @ horas em Alola.\c\nAqui na cafeteria, oferecemos aos clientes\num momento de sossego.
1 Volte logo para nos visitar!
2 O que posso preparar pra você hoje?
3 Limonada
4 Cacau Tapu
5 Leite Moomoo
6 Suco de Caxí
7 Chá Roserade
8 Café Komala
9 @ custa $@.\nTudo bem?
10 Esta é uma receita exclusiva da casa, com\nmuitas Frutas fresquinhas colhidas em Alola.\c\nO sabor bem docinho deixa um gostinho bom\nna boca por horas.
11 Basta um gole pra se apaixonar.\c\nÉ um leite tao suave e tao saboroso que dá\naté vontade de ter uma Miltank como mae.
12 Saboreie a harmonia entre o doce e o azedo\nque só a Caxí criada sob o sol de Alola\r\nsabe deixar no ponto.
13 Misturamos Frutas de todo tipo pra fazer\nesta Limonada especial!\c\nÉ uma onda de docura e frescor que pode\naté te engolir!
14 Leite Moomoo!\c\nBeba de um gole só pra abrir um sorriso\nno rosto e no coracao!
15 Este chá tao perfumado é feito com o extrato\ndas folhas favoritas de Roserade.\c\nDepois de beber, pode até bater aquela vontade\nde entrar na Danca das Pétalas.
16 Deixa pra lá
17 Depois de uma aventura cansativa, nada como\nrelaxar com uma xícara quente de Cacau Tapu.\r\nExperimente gelado também. Vai adorar!
18 As Frutas Caxí nao se dao bem com vento nem\ncom frio. Mas, sob o sol de Alola, elas têm\r\ntudo pra crescer e dar o melhor de si.\c\nOu seja, ficam uma delícia.
19 Saboreie este chá suave. Para prepará-lo,\nfermentamos as folhas favoritas do Pokémon\r\nRoserade.
20 Esta Limonada é artesanal, feita à mao.\nDeve ser bem melhor do que aquela que se\r\ncompra nas máquinas.\c\nÉ melhor, né?
21 Creme de chocolate...\c\nO Cacau Tapu é tao bom que você até esquece\nde contar as calorias!\c\nAcho que vou parar de me preocupar com o\nacúcar no sangue e tomar um pouco também.
22 Nao acha que um suco azedinho faz um bem\ndanado pro corpo?\c\nClaro que é só uma sensacao, mas o sabor\neu garanto.
23 Que sabor tao intenso e suave ao mesmo tempo...\c\nO Cacau Tapu aquece a gente por dentro.\nÉ como se os tapu estivessem cuidando de nós.
24 Quando sentir arder, mantenha a pose.\nQuando vier o azedinho, mostre que aguenta\r\no tranco.\c\nAgora tente beber um copo de Suco de Caxí\nassim, de um gole só!
25 O café de Alola é famoso no mundo inteiro.\c\nAté Granbull, aquele Pokémon tímido com cara\nde bravo, abre um sorriso quando toma um pouco.
26 O Cacau Tapu melhora a circulacao e ajuda\na relaxar.\c\nCom uma pitadinha de sal também fica ótimo.
27 Pra fazer este suco, esprememos as cascas\nde Frutas Caxí recém-colhidas em Akala.\c\nA polpa eu comi toda! Ardia que era uma loucura!
28 Olha o amargor escorrendo na xícara...\c\nUm gole só e você pode cair no sono feito\no Pokémon Komala.
29 Preparei este Leite Moomoo com o leite que\nacabei de tirar.\c\nAo beber, deixe o leite passear devagar\npela língua.
30 Descascar uma Fruta Caxí deixa os dedos\nformigando.\c\nMas garanto que este suco é melhor até que\no Suco de Fruta feito por Shuckle!
31 Virei aprendiz de um barista misterioso e,\ndepois de muito sufoco, finalmente recebi\r\npermissao pra preparar café.\c\nE o que preparei foi este mítico Café Komala.
32 Amassamos Frutas de todo tipo e misturamos\ntudinho!\c\nViva você, que pediu esta Limonada especial!
33 Como é bom tomar Leite Moomoo fresquinho\nde um gole só!
34 Ao provar o Chá Roserade, a primeira coisa\nque você sente é um Aroma Doce no ar.\c\nBeba enquanto está quente pra aproveitar\nao máximo esse perfume!
35 Aqui em Alola colhemos tantas Frutas que\nusamos mais de 50 variedades no preparo\r\ndesta bebida.\c\nMas, pra falar a verdade, dá uma preguica\nde usar tantas que eu só ponho umas 47.
36 Este Cacau Tapu é a especialidade da casa.\c\nAliás, sabia que a palavra “tabu” pode ter\nsurgido aqui mesmo em Alola?\c\nMas, pra falar a verdade, me dá preguica de\nconferir se é verdade ou nao.
37 O Leite Moomoo vem de Miltank.\c\nCá entre nós, na Cidade de Goldenrod tem uma\nLíder de Ginásio chamada Whitney que tem\r\numa Miltank.\c\nOuvi dizer que a Miltank dela dá um Leite\nMoomoo de primeiríssima qualidade.\c\nMas, pra falar a verdade, me dá preguica de\nconferir se é verdade ou nao.
38 Este é o melhor Cacau Tapu que já fiz na vida.\nSaboreie com calma.\c\nÉ claro que vou continuar me esforcando pra\nfazer um Cacau Tapu ainda melhor.
39,40 Antigamente, o Leite Moomoo era considerado\num remédio muito nutritivo.\c\nTome dois copos por dia e, tirando uma dorzinha\nde barriga de vez em quando, você vai esbanjar\r\nsaúde!
41 Só vou conseguir preparar e servir o melhor\ncafé se continuar batalhando com Pokémon até\r\nsuperar meu mestre, um barista misterioso.
42 Usamos Frutas tao maduras que quase já\npassaram do ponto. É isso que dá à nossa\r\nLimonada um sabor sem igual.\c\nTemos muito orgulho de como ela é azeda.
43 Tivemos que batalhar com Roserade pra juntar\ntodas as folhas deste chá.\c\nAproveite bem cada gole. Senao meu neto,\nque foi buscar as folhas, nunca mais vai\r\nter sossego.
44 Fazemos uma mistura de graos que importamos\nde uma regiao distante.\c\nOu seja, você pode descobrir vários sabores\nnovos de uma só vez!\c\nPensando bem, talvez nem seja certo chamar\nisto de Café Komala.
45 Entendido! Só um instante, por favor...
46 Aqui está!\c\n@ só pra você!
47 Desculpe, mas parece que desta vez faltou\num pouquinho de dinheiro.\c\nFico muito feliz por você gostar tanto das\nnossas bebidas. Agradeco a visita!
48 Aqui está. Isto vai te fazer bem.
49 Aqui está. Isto vai clarear suas ideias.
50 Aqui está. Isto vai te despertar.
51 A turma mais descolada que vai fazer o teste\nna Colina Brooklet está tomando Cacau Tapu.\c\nPokémon de Planta e Elétricos sao muito\nbons no ataque contra os do tipo Água.
52 A turma mais descolada que vai fazer o teste\nna Colina Brooklet está tomando Leite Moomoo.\c\nPokémon de Planta e Elétricos sao muito\nbons no ataque contra os do tipo Água.
53 A turma mais descolada que vai fazer o teste\nna Colina Brooklet está tomando Suco de Caxí.\c\nPokémon de Planta e Elétricos sao muito\nbons no ataque contra os do tipo Água.
54 Este é o melhor Leite Moomoo de toda Alola!\c\nNao vou te cansar contando tudo que foi\npreciso pra trazer o leite até aqui, mas tente\r\nimaginar enquanto bebe.\c\nAliás, se nao beber tudo, posso ficar com o resto?
55 Faco o Chá Roserade bem forte. Se ficar fraco,\nvocê nao vai sentir o efeito que procura, por\r\nmais xícaras que tome.\c\nSe quiser suavizar o sabor, vá acrescentando\nLeite Moomoo aos poucos.
56 Se está caindo de sono, é hora de um Café\nKomala. Ainda estou acertando o sabor,\r\npra falar a verdade.\c\nA água aqui no alto da montanha é fria,\nentao é difícil acertar o ponto.
57 Sabia que o “ada” de Limonada vem lá\nda regiao de Kalos?
58 Este Cacau Tapu leva bastante Leite Moomoo\npra ficar com o sabor mais rico e intenso\r\npossível.
59 Tomar Chá Roserade aqui pertinho das estrelas...\nSó de imaginar já é uma delícia, né?
60 Este doce é popular na Cidade de Lumiose,\nna regiao de Kalos.
61 Esta barra de doce é uma especialidade da\nVila Mahogany, na regiao de Johto.
62 Este sorvete é uma especialidade da Cidade\nde Castelia, na regiao de Unova.
63 Esta é uma receita autêntica da Cidade\nde Eterna, na regiao de Sinnoh.
64 Este lanche é uma especialidade da Cidade\nde Shalour, na regiao de Kalos.
65 Estes biscoitos sao uma especialidade da\nVila Lavaridge, na regiao de Hoenn.
66 Este chocolate é doce até dizer chega.
67 Só podemos dar um por dia, mas aceite\num biscoito por conta da casa.
68 Queremos oferecer uma cortesia da casa\npara seus Pokémon.
69 Os Pokéfeijoes sao uma especialidade de Alola,\ne os Pokémon adoram comê-los!\c\nDê alguns aos seus Pokémon no Pokécuidado\ne eles vao se apegar mais a você!
''','story_text')
