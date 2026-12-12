"""Entry-specific clothing-shop labels, dialogue and named patterns."""
from translate_misc_ui import put,preserve

put(48,{
1:'Dinheiro',3:'O que deseja comprar?',4:'Olhar no espelho',5:'Trocar de roupa',6:'Ja comprado',
8:'O que deseja vestir?',9:'Nao ha chapeus disponiveis.',10:'Nao ha acessorios de cabelo disponiveis.',
11:'Nao ha oculos disponiveis.',12:'Nao ha blusas disponiveis.',13:'Nao ha pecas de baixo disponiveis.',
14:'Nao ha meias disponiveis.',15:'Nao ha calcados disponiveis.',16:'Nao ha bolsas disponiveis.',
17:'Fica $[VAR NUM7(0000,002C)]. Tudo bem?',18:'Deseja vestir o que acabou de comprar?',
19:r'Você escolheu algumas pecas diferentes.\nDeseja vestir esta combinacao?',
20:r'Muito obrigado!\c\nSe quiser trocar de roupa, pode usar\nqualquer provador que encontrar por perto!',
21:'Você nao tem dinheiro suficiente!',22:'Você ja comprou este item.',23:'Nao é possivel escolher esse item agora.',
24:r'Fica $[VAR NUM7(0000,0000)].\c\nTudo bem nao poder usar esse acessorio\ncom seu estilo atual?',
25:'Sim',26:'Nao',
27:r'Botao Y:\n  Aproximar / Afastar\n\nBotao L / Botao R:\n  Girar à esquerda / à direita\n\nCima/Baixo:\n  Mover para cima e para baixo com zoom',
28:'Moedas Festival',29:'[VAR NUM7(0000,002C)] MF',30:'Qual combinacao você prefere?',
31:r'É desta cor que deseja tingir\na peca [VAR 0181(0000)]?',32:'Custa [VAR NUM7(0000,002C)] MF. Tudo bem?',
33:r'Obrigado pela confianca!\c\n*chuá chuá chuá*\n*chuaaa chuaaa*\c\n*flaap flaap flaap*\c\n*vrrrrmmmmmmmm*\c\n... ... ...\c\nAqui esta! Tudo pronto.\c',
34:r'Deseja vestir a peca que\nacabou de tingir?',35:'Você nao tem Moedas Festival suficientes!',
36:'Você nao tem nenhuma peca que possa ser tingida.',
37:r'E, como cortesia, também vou atualizar\na foto do seu documento!',38:'O que deseja tingir?'})
preserve(48,[0,2,7],'Variavel de peca de roupa ou valor monetario; sem palavras fixas.')
put(49,dict(enumerate([
'Branco','Preto','Cinza','Bege','Vermelho','Azul','Rosa','Roxo','Azul-marinho','Verde','Laranja','Amarelo','Marrom',
'Vermelho vivo','Azul vivo','Rosa vivo','Roxo vivo','Azul-marinho vivo','Verde vivo','Laranja vivo','Amarelo vivo',
'Vermelho pastel','Azul pastel','Rosa pastel','Roxo pastel','Azul-marinho pastel','Verde pastel','Laranja pastel','Amarelo pastel',
'Vermelho escuro','Azul escuro','Rosa escuro','Roxo escuro','Azul-marinho escuro','Verde escuro','Laranja escuro','Amarelo escuro',
'Multicolorido cinza','Multicolorido bege','Multicolorido vermelho','Multicolorido azul','Multicolorido rosa',
'Multicolorido roxo','Multicolorido azul-marinho','Multicolorido verde','Multicolorido laranja','Multicolorido amarelo',
'Azul-claro','Preto desbotado','Cinza-claro','Flores','Cruel','Cruel raro','Raio','Raio raro','Ordem','Ordem rara',
'Pescoco longo','Pescoco longo raro','Escamoso','Escamoso raro','Lodo','Listrado','Estampa floral','Lendario',
'Semente','Abelha venenosa','Agua-viva','Caranguejo peludo','Fruta','Pepino-do-mar'])))
put(50,{
0:'Blusas',1:'Pecas de baixo',2:'Meias',3:'Calcados',4:'Bolsas',5:'Chapeus',6:'Oculos',7:'Acessorios de cabelo',
8:'Camiseta lisa',9:'Camiseta gola V',10:'Camiseta gola V listrada',11:'Camiseta listrada casual',
12:'Camiseta tropical',13:'Camiseta floral',14:'Camisa polo',15:'Camiseta de losangos',16:'Camiseta Cherrim',
17:'Camiseta de gravata',18:'Camiseta Leppa',19:'Camiseta Chatot',20:'Camisa de risca de giz',
21:'Camisa com colarinho',22:'Polo de estrelas',23:'Regata Mar de Alola',24:'Regata universitaria',25:'Regata',
26:'Regata tropical',27:'Regata de surfe',28:'Regata floral',29:'Regata esportiva',30:'Regata Gothorita',
31:'Regata Sandygast',32:'Regata atlética',33:'Regata com babados',34:'Regata de bolinhas com babados',
35:'Regata Luvdisc',36:'Regata Luvdisc',38:'Regata pied-de-poule',39:'Regata Cobra',40:'Blusa Iconica',
41:'Regata Guardiao do Osso',42:'Regata Lobo',43:'Regata Escama Dura',44:'Regata Sombria',45:'Regata Skull',
46:'Blusa com babados',47:'Blusa listrada com babados',48:'Blusa floral',49:'Blusa de grife',
50:'Shorts casuais',51:'Calca capri',52:'Shorts de pregas',53:'Bermuda esportiva',54:'Shorts esportivos',
55:'Bermuda atlética',56:'Shorts atléticos',57:'Bermuda cargo lisa',58:'Bermuda cargo camuflada',
59:'Calca capri canelada',62:'Shorts jeans desfiados',63:'Jeans desgastados',64:'Bermuda cargo estampada',
65:'Shorts jeans cortados',66:'Saia rodada floral',67:'Saia rodada com barra',68:'Minissaia plissada',
69:'Minissaia xadrez',70:'Meias de cano médio',71:'Meias acima do joelho',72:'Meias até o joelho',
73:'Meias camufladas acima do joelho',74:'Meias esportivas até o joelho',75:'Meias acima do joelho',
76:'Alpargatas',77:'Tênis de cano baixo',78:'Tênis esportivos',79:'Sandalias de tiras',80:'Mocassins',
81:'Sapatilhas aquaticas',82:'Calcados de trilha',83:'Sandalias de salto baixo',84:'Mocassins com tira',
85:'Bolsa carteiro',86:'Bolsa de ombro com babados',87:'Bolsa transversal esportiva',88:'Bolsa esportiva',
89:'Mochila esportiva',90:'Bolsa colegial',91:'Mochila de explorador',92:'Mochila de couro',
93:'Mochila de nailon',94:'Bolsa de ombro de nailon',95:'Boné urbano',97:'Chapéu trilby',
98:'Boné atlético',99:'Boné esportivo',100:'Chapéu de praia',101:'Boné de beisebol',102:'Boné casual',
103:'Presilha de flor',104:'Oculos de armacao grossa',105:'Presilha de gema',106:'Oculos de sol grandes',
107:'Tiara Estrela-do-mar',108:'Tiara com laco de cetim',109:'Oculos espelhados',110:'Oculos aviador',
111:'Blusa frente unica',112:'Blusa frente unica listrada'})
print('Clothing UI drafts persisted; Japanese labels interpreted as clothing categories, not dummy strings.')
