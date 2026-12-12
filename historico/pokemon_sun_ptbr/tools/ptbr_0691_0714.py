from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
put(691,{0:r'O velho Molayne e Sophocles sao unha e carne.\nPassam dias e noites em claro jogando juntos\r\ne fazendo sabe-se lá mais o quê.\c\nÉ incrível que ainda consigam dar conta\ndo trabalho, mas sobra para o resto de nós...',1:'Bip bop.'})
put(692,{0:'É um globo celeste que representa o universo!',1:r'Aprendi muito com o Mozao.\c\nEle nunca dá moleza, seja numa batalha\nPokémon ou numa partida\r\nde videogame.\c\nPor isso quero muito ajudar o Mozao\na concluir sua pesquisa um dia...[VAR 0114(0010)]',2:r'Parece divertido? Pronto, já é motivo\nsuficiente para comecar![VAR 0114(001C)]'})
put(693,{
0:r'É uma maquete de uma turbina a vapor\nmovida por um gerador geotérmico.',
1:r'É uma miniatura de toda\na Usina Geotérmica!',
2:r'Está passando um documentário sobre\nenergia geotérmica na TV.\c\nAparece um Treinador Pokémon de uma regiao\ndistante chamado de “Líder de Ginásio”.\c\nEle está medindo o calor que vem do solo\ncom a ajuda dos seus Pokémon.',
3:'Ah, olá! Olá! Alola![VAR 0114(0034)]',
4:r'Aqui em Alola, erupcoes vulcânicas podem\nproduzir fios longos e finos de magma...\r\nEles formam fios de vidro que parecem cabelos!\c\nMas os pelos dos Diglett daqui nao sao de vidro.\nSao bigodes feitos de um material metálico.\c\nEles os usam para se comunicar e como\nsensores para investigar os arredores.[VAR 0114(0034)]',
5:r'Tome!\nEu queria dar isto a você.[VAR 0114(0034)]',
6:r'Espero que tente completar sua Pokédex.\nPelo bem de Rotom também![VAR 0114(0034)]',
7:r'É uma foto de uma usina de Kanto.\c\nUma vez, a falta de uma única Peca de Máquina\nfez a usina inteira parar de funcionar.\c\nEla ficou abandonada por um tempo, mas dizem\nque foi lá que o Pokémon Lendário Zapdos\r\nse revelou aos humanos certa vez.',
8:r'É uma foto de uma usina de Kalos.\c\nEm Kalos, a luz do sol é captada no espaco.\nDela se extrai energia em forma de micro-ondas,\r\nque podem ser enviadas de volta\r\nà superfície do planeta.\c\nUm Pokémon chamado Porygon\najuda no trabalho no espaco.',
9:r'É um folheto da usina.\nEste fala dos Pokémon que vivem no subsolo.\c\nEm Kanto, os Dugtrio trabalham em trio e cavam\ntúneis a 60 milhas de profundidade.',
10:r'Veio visitar? Ótimo! Aqui na Usina Geotérmica,\nadoramos fazer novos amigos\r\npara compartilhar nossa energia!',
11:r'O separador de vapor\c\nNos reservatórios geotérmicos subterrâneos,\nhá água sob alta pressao, aquecida\r\npelo magma no interior do planeta.\c\nEste aparelho separa o fluido aquecido\ndos reservatórios em vapor e água quente.',
12:r'As turbinas a vapor\c\nAo passar pelas pás da turbina,\no vapor a faz girar sobre o próprio eixo,\r\nmantendo o movimento para gerar energia.',
13:r'O gerador\c\nAs turbinas a vapor giram a 3.600 rotacoes\npor minuto, acionando o gerador\r\ne produzindo eletricidade.\c\nPode lembrar o órgao gerador de Vikavolt,\nmas o princípio é completamente diferente.',
14:r'A torre de resfriamento\c\nÉ aqui que esfria a água proveniente\ndo vapor usado pelo gerador.\c\nQuando esfria o bastante, ela pode ser\nreutilizada para resfriar mais vapor.',
15:r'Producao de energia geotérmica: etapa 1\c\nCom a ajuda de Pokémon escavadores,\ncientistas procuram saídas subterrâneas\r\nde vapor perto de vulcoes ativos.',
16:r'Producao de energia geotérmica: etapa 2\c\nA construcao da usina leva muito tempo\ne conta com a ajuda de muitos Pokémon\r\ncapazes de trabalhar no subsolo.',
17:r'Producao de energia geotérmica: etapa 3\c\nO vapor produzido naturalmente pelo calor\ndo subsolo é usado para girar as turbinas\r\ne gerar eletricidade.',
18:r'Producao de energia geotérmica: etapa 4\c\nA Usina Geotérmica produz energia limpa,\nboa para o meio ambiente, pois sua pegada\r\nde carbono é relativamente pequena.',
19:r'Há lembrancas à venda, como toalhas\ne outros artigos com o símbolo da Usina Geotérmica.',
20:r'Há lembrancas à venda, como cartoes-postais\ncom fotos da Usina Geotérmica e lanches\r\nfeitos com Frutas cozidas no vapor\r\nque sai do Monte Blush!',
21:r'Boas-vindas à Usina Geotérmica!\nSaiba tudo sobre a usina...É eletrizante!',
22:r'Boas-vindas à Usina Geotérmica!\c\nLeia sobre nossa usina sem pressa.\nAqui o tempo passa devagar...\r\nPode-se dizer que seguimos o tempo geológico!',
23:r'Nossa turma veio numa excursao, entao\nalugamos um Expresso Exeggutor inteiro!',
24:r'Quanta tecnologia conseguimos criar\ncom a ajuda dos Pokémon, hein?',
25:r'O subsolo do planeta é enorme!\nSerá que às vezes saem Pokémon de lá?',
26:r'Pokémon com a Habilidade Armadura de Magma\nnunca ficam congelados!',
27:r'Humm...Eu é que dou aula, mas a única coisa\nque entendi de tudo isso é que Pokémon\r\ne vulcoes têm um poder incrível!',
28:r'Acha que algum Pokémon enorme\ncriou os vulcoes de Ula’ula?\c\nEntao devemos agradecer a esse Pokémon\npor morarmos aqui hoje! Ha!'})
put(694,{0:r'Sabe aqueles momentos em que você\nnao faz nada e só fica de preguica...\r\nPodem ser uma coisa linda.',1:r'Será que, quando evoluem, seus Pokémon\npensam “Isso! Finalmente!”?',2:r'A Ilha Ula’ula é tao grande que nem sempre\ndá para ir a todo lugar montando em Pokémon.\r\nMuita gente também pega o ônibus.',3:r'É-é sério?!\nAcabei de receber um Mewtwo na Troca Surpresa!!!'})
put(695,{0:r'Conhece aquele cientista chamado Colress?\c\nEle se gabou de que os aparelhos que usa no corpo\nsao refrigerados a água para dar mais conforto.',1:r'Temos muitos professores aqui\nna regiao de Alola, nao é?\c\nSerá que tem a ver com o clima\nagradável e tranquilo daqui?',2:'Griiime.',3:r'Sabe como alguns Pokémon roubam PS de outros\ncom golpes como Absorcao e Megadreno?\c\nSerá que o gosto muda conforme a espécie\ndo Pokémon de quem roubam os PS?',4:r'Você visita o Poké Pelago?\c\nSe deixar seus Pokémon brincando por lá,\nconsegue um monte de Pokéfeijoes.'},preserved=(2,))
put(696,{0:r'Zzz...zzz...\c\nJá chega, Recruta!\nVolte para a Pokébola!',1:'Hu, hu, hu...',2:'Sss sss sss...'},preserved=(2,))
put(697,{0:r'Com Impiedoso, a Habilidade de Mareanie\ne Toxapex, todo ataque contra um alvo envenenado\r\né um golpe crítico. Que crueldade, hein?',1:r'A mesma bebida tem um sabor diferente\nem cada cafeteria!',2:r'Você parece entender de cafeterias.\nGostei de você! Tome isto!',3:r'Os Pokémon de Alola sao muito interessantes,\nassim como nossas bebidas!',4:'Meeean!',5:r'Um Pokémon com Receptor herda a Habilidade\nde um aliado derrotado. Assim, fica com a mesma\r\nHabilidade do aliado que desmaiou!',6:r'Um Pokémon com Poder da Alquimia\ntroca sua Habilidade pela de um aliado\r\nque foi derrotado!'},preserved=(4,))
put(698,{0:r'A Liga Pokémon é o melhor lugar para\ndisputar as melhores batalhas Pokémon\r\ne decidir quem é o melhor Treinador Pokémon!',1:r'As batalhas aqui serao mais intensas\ne difíceis do que dá para imaginar!\c\nAproveite enquanto está aqui\npara se preparar o melhor possível.',2:r'Meu Starmie é mesmo intrometido...\c\nMe ensinou desde o básico das batalhas\naté as estratégias do amor!',3:'Mi? Mi? Mi?'},preserved=(3,))
put(699,{0:r'Meu Starmie...\c\nEle anda apontando para o espaco\ne acendendo o núcleo...Será...\r\nSerá que está enviando alguma mensagem?',1:'Mie!',2:r'O Sistema de Armazenamento Pokémon dos PCs\nfoi criado por Bill, um homem de Kanto.\c\nMas aqui em Alola é o próprio senhor Molayne\nque cuida da manutencao do sistema.',3:r'Adoro ter uma cafeteria no Centro Pokémon!\c\nAqui no alto da montanha, as bebidas\ncostumam custar os olhos da cara!',4:r'Eu descanso aqui na cafeteria enquanto meu\nparceiro relaxa no Poké Pelago.\c\nAhhh, que vida boa...'},preserved=(1,))
put(700,{0:'A porta está bloqueada...'})
put(706,{0:r'Só dá para saber quem será kahuna\ndepois da escolha, jovem.\c\nAté os humanos às vezes precisam se curvar\naos caprichos de certos Pokémon.',1:r'A Equipe Skull surgiu de um grupo que se formou\nem torno de um antigo kahuna.\c\nMas tudo desmoronou quando a ira\ndos tapu caiu sobre eles!',2:r'Há livros na mesa...\nUm deles se chama “História dos Kahunas das Ilhas”.',3:r'Esse imbecil do Guzma...\nEle é mesmo um idiota de primeira![VAR 0114(0018)]'})
put(707,{0:r'O deserto muda a cada dia, pois o vento\nnunca para de mover a areia.\c\nE em algum lugar no meio dessa confusao\nficam as Ruínas da Abundancia...\c\nSerá que Tapu Bulu só quer ficar sozinho?',1:'Woodee wood!'},preserved=(1,))
put(708,{0:r'Golpes como Chifre Broca e Guilhotina quase\nnunca acertam quando você precisa.\c\nChega! Cansei de apostar na sorte!\nVou largar esse hábito de vez!\r\nPode apostar!',1:r'Vou direto ao ponto...\nReto e certeiro como uma flecha.',2:r'...Ei, isso me lembra uma coisa.\c\nQue fim levou aquele cara que vivia\nchamando todo mundo de cabeca-oca?',3:'Gri-i-ime...',4:r'Qual é o problema dele?!\nNao vê que estao invadindo aqui?!',5:r'Qual é o problema dele?!\nPor que nao para de me encarar?\r\nSerá que reparou como sou atraente?!'},preserved=(3,))
put(709,{0:r'Vamos sair para cacar Frutas.\nVamos achar uma bem grande! ♪',1:r'Ruh-ruh!\nRass!'},preserved=(1,))
put(710,{1:r'Para entrar no Grande Canion de Poni,\nprecisa antes da permissao do kahuna.',2:r'A trilha do Grande Canion de Poni é difícil\ne leva ao nosso altar mais sagrado.\r\nMas acho que você e sua equipe dao conta!',5:'Mam mam!',6:'Cham cham!'},preserved=(5,6))
put(712,{0:r'Claro que pode passar por aqui...\nquando for campeao, é claro!'})
