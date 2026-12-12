from story_batch import put
from text_codec import make_branch
from workbench import read,bank_path,write
put(405,{
0:r'O-o que você pensa que está fazendo, hein?!\nAlguém deixou você entrar aqui?!\c\nN-nao que eu esteja fazendo alguma coisa!\nNao fiz nada! Quer brigar?!',
1:'Sim, vamos lutar!',2:'Estou indo embora',
3:r'F-foi o que pensei! Folgado!\c\nUfa...\c\nQuer dizer...Nao tenho nada com você!\nEntao cai fora! Some!',
4:r'Você...o quê?\nO quêêê?!\c\nAhhhhh... ... ...\c\nNao! Nao, nao, nao! Nao tenho tempo pra você!\nEu acabaria com você mesmo! Nem vale a pena!\c\nE-entao fique com isto! Use pra treinar\ne volte quando valer meu tempo!',
5:r'O-o quê? Achei que tinha me livrado de você!\nVai treinar antes de me encher!',
})
put(406,{
0:'Szz...',
1:r'Há algo escrito no peito dele...\c\n“Sou apenas um pobre Hypno.\nCompartilhe um pouco de amor.”\c\nO estranho Hypno continua encarando você...',
2:'Ignorar',3:'Dar $1',4:'Dar $100',5:'Dar $1.000',
6:'Bah!',7:'Hunf!',8:'Zzz.',
9:r'Caramba!\nVocê vai mesmo me dar tudo isso?!',
10:r'Parecia um Hypno, mas é só uma\npessoa fantasiada de Pokémon...',
11:r'Olha só que generosidade!\nAchei que alguém me daria dinheiro se\r\nfingisse ser um Pokémon, mas nao tive sorte...\r\naté agora!\c\nVocê é meu primeiro grande doador!\nUm exemplo para a humanidade!\c\nEstou tao emocionado que preciso\nretribuir de algum jeito. Tome isto!',
12:r'Descansar parece um bom golpe para Hypno, né?\c\nNao vou devolver seu dinheiro, é claro,\nmas fico feliz em dar isso a você!',
13:r'Agora é melhor voltar ao trabalho!\c\nNao ganho nada se descobrirem meu segredo,\nentao nao fale mais comigo!',
14:r'Szz...\n(Xô! Me deixe em paz!)',
},preserved=(0,6,8))
put(407,{
0:r'Ouvi dizer que outras regioes têm\nuns lugares chamados Creches Pokémon...\c\nParece que você deixa Pokémon lá\ne eles criam seus Pokémon para você.',
1:r'Aqui em Alola temos Bercários, mas\nsó tomamos conta dos seus Pokémon.\c\nNao ajudamos a ficarem fortes nem a aprenderem\ngolpes, mas acho que sai mais barato!',
2:r'Ah, tem mais uma coisa!\nSe deixar dois Pokémon juntos no\r\nBercário, às vezes encontra um Ovo!\c\nJá que estamos falando nisso, quer um\ndos Ovos que encontrei aqui recentemente?',
3:r'Obrigada por ficar com ele!\c\nE nao tente quebrá-lo só porque\nnao aguenta esperar para ver o que tem dentro!\c\nSe bem que nunca ouvi falar de um Ovo Pokémon\nse quebrar antes de estar pronto para eclodir.',
4:r'É mesmo? Bem, vou guardar por enquanto.\nMas, se mudar de ideia, este Ovo pode ser seu!',
5:r'Quer um dos Ovos que encontrei\naqui no Bercário recentemente?',
6:r'Se levar um Ovo Pokémon com você,\nlogo vai nascer um Pokémon.\c\nAposto que ele fica feliz perto\nda sua equipe, mesmo antes de nascer.',
7:r'Nossa! Nao consegue nem receber um Ovo?!\nQuantos Pokémon você capturou?!\c\nVou guardar por enquanto,\nmas é seu se quiser.',
})
put(408,{
0:r'Olhe só esses bíceps!\nEstao transbordando de forca!\r\nSao tao grandes que parecem prestes a explodir!',
1:r'Já imaginou a que distância daria para mandar\numa bola de golfe com esses músculos?!',
2:'Mah...',
3:r'Machamp parece desconfortável...\c\nDeve interromper os dois?\nProvavelmente vai acabar numa batalha...',
4:'Interromper',5:'Deixar pra lá',
6:r'Ah, com licenca?\nO que pensa que está fazendo?\c\nContratamos este grandao como nosso ajudante de golfe.\c\nEstamos no meio de algo importante,\nentao que tal parar de encher?',
7:'É, cai fora, pode ser?',
8:r'É sério mesmo?\nVocê só tem um Pokémon em condicoes de lutar!\c\nNao vale nem a pena batalhar\ncom alguém assim!',
9:'Qual é o seu problema...',
10:r'Pois é, né? Acabou com o clima.\nVamos embora...',
11:r'Ah, seu...\c\nO que foi aquilo, hein?\nQuer bancar o herói ou algo assim?\c\nPor que foi fazer aquilo, hein?\c\nEu nao sou um Pokémon...\nSou um ser humano de carne e osso, entendeu?!\c\nIsto é só uma fantasia!',
12:'Sério, '+make_branch('GENDBR',0xFF,'cara','moca')+r'...\nVeio aqui só pra estragar meu dia?\c\nAcabou com todo o trabalho que tive\npra me disfarcar de Machamp ajudante de golfe...\c\nEu ia ganhar uma grana com esse servico!\c\nAí...você tinha que aparecer\npra tentar me “salvar”...\c\nCara, dá vontade de chorar...\nMas sei que só queria ajudar.\c\nNao consigo ficar bravo com você...\nEntao tome...Fique com isto...',
13:r'Agora cai fora...\nE nao fale mais comigo...',
14:r'Mah...\n(Eu disse pra nao falar comigo...)',
},preserved=(2,))
put(409,{
0:r'Oi. Gostaria de dar as boas-vindas à minha loja,\nmas, infelizmente, nao posso no momento.',
1:'Peli peli!',
2:r'Esse aí é meu parceiro.\nPelly, o Pelipper.\c\nEle me ajuda nas entregas usando\nesse bicao e a bolsa que tem na garganta.',
3:'Peli peli.',
4:r'Costumo viajar pelas ilhas e vender\nminhas mercadorias onde desembarco.\c\nMas faz tempo que estou em Poni,\ne meu estoque praticamente acabou.',
5:r'Estou numa maré ruim, e Pelly aqui\npraticamente grita de tanto tédio.',
6:'... ... ...',
7:r'Ei! Eu disse que você grita de tédio!\nQue tipo de parceiro é você?!',
8:'... ... ...',9:'Mas você...',
10:r'Enfim, agradeco por ter passado aqui\nmesmo assim. Espero que aceite isto.',
11:'Esses dois reforcos de poder sao muito valiosos!',
12:r'Sei que é um presente generoso, mas sou assim!\nNao é, Pelly?\c\nPelly?',
13:'... ... ...',
14:r'Qual é! Dá uma forcinha, Pelly!\nAchei que você fosse meu parceiro!',
15:r'Eu deveria voltar logo para o mar,\nmas aqui é tao agradável.\c\nNós, o povo do mar, nossa chefe e até eu,\ntodos acabamos nos apaixonando por Poni.',
16:'Peli pelip.',
},preserved=(1,3,6,8,13,16))
put(410,{
0:r'...Ah. Olá?\nQuem é você?',
1:'Sou [VAR TRNAME(0000)]',2:'Conheco Kiawe',
3:r'Ah, claro! Agora lembrei.\nDesculpe, nao sou bom com nomes.',
4:r'...Tem certeza disso?\nHá quanto tempo conhece ele, hein?\c\nGa, ha, ha! Só estou brincando.\nGosto de ver gente jovem com confianca.\c\nMas acho que sei quem você é.\nVocê é [VAR TRNAME(0000)], nao é?',
5:r'Sou o pai do Kiawe.\nFico feliz por ele ter feito amizade com você.\c\nVocê é o primeiro campeao de Alola,\nnao é?\c\nE tao jovem!\nQue grande conquista.',
6:r'Acho que devo dar um presentinho\npara ajudar a comemorar seu título de campeao.',
7:r'Dê isto a um Rhydon para segurar\ne troque com um amigo. Vai ver o que acontece.\c\nÉ claro que nao há Rhydon nativos de Alola,\nmas, se encontrar um, experimente por mim, hein?',
8:r'Meu filho ficou muito feliz\nquando soube que você virou campeao.\c\nEspero que continuem amigos. Pode nao parecer,\nmas ele sempre foi uma crianca solitária.',
})
# Silent beats are deliberate dialogue, not Pokemon names.
p=bank_path('story_text',409)
b=read(p)
for i in [6,8,13]: b['records'][i]['reason']='Pausa silenciosa intencional no dialogo, preservada exatamente.'
write(p,b)
