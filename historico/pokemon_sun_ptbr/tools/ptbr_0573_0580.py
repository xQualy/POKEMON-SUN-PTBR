from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
for part in r'''573
0 Bom dia! Boas-vindas ao Hotel Canto da Maré.
1 Cabe de tudo na Bolsa de um Treinador, né?\c\nSe eu pudesse, entrava numa Bolsa pra pegar\ncarona na aventura de alguém!
2 Beleza! A próxima parada é o rancho!\nÉ só atravessar a Vila Paniola!
3 =Vocalizacao de Pokémon.
4 =Vocalizacao de Pokémon.
5 A brisa do mar danca em Heahea\nno dia que passo com você. [U+E09A] \c\nTelhados azuis a perder de vista,\nsem fim como o mar que os vê. [U+E09A]\c\nLumineon dancam sobre as ondas,\nnosso rosto cora feito o sol ao se por. [U+E09A]\c\nVenha ouvir o canto do mar,\nvenha ouvir a vida cantar. [U+E09A]\c\nA qualquer hora, espero por você...\nVenha ao Hotel Canto da Maré! [U+E09A]
6 É uma foto do dia em que o hotel abriu.
7 É um quadro de um tipo de flor que alguns\nPokémon adoram.
8 É um quadro de Luvdisc, o Pokémon Encontro,\nnadando ao por do sol.
9 A cena mostra o talento impressionante de\nWailord, o Pokémon Baleia Flutuante, para\nsaltos em altura.
10 Adoraria aprender tudo sobre a regiao de\nAlola com uma moca tao encantadora.
11 Ah, seu...! Está tentando baixar meu Ataque,\ncomo um Pokémon usando Encantar?
12 Olha aí uma coisa que nao se vê todo dia...\nIsso nao é uma Rotom Dex?\c\nSe ampliar o mapa, dá pra ver em detalhes\nonde cada Pokémon vive, né?
13 Ah!\n@...\c\nDesculpe... Vi umas pessoas parecidas com\naqueles capangas da Equipe Skull e fiquei com medo.\c\nTentei desviar deles e acho que acabei\nperdendo a hora do encontro...\c\nAh! Mas nao se preocupe. Está tudo bem.\nNa verdade, era aqui que eu queria estar...\c\nVai fazer mais um dos seus testes,\n@?\c\nPelo que li, acho que o local de teste mais\npróximo fica subindo a Rota 4.@
14 É a lista de espera por mesas no restaurante.\c\nVamos ver. A maioria das pessoas da lista\nestá esperando há... até dez anos?!
#574
0 Poucas coisas me dao tanta alegria quanto\nachar um dos tesouros escondidos de Alola.
1 Nao dá pra mudar o apelido de um Pokémon\nque você recebeu numa troca.\c\nO apelido do meu Magnemite é Chrome Dome.
2 =Vocalizacao de Pokémon.
3 Aqui estao as melhores lembrancas, lado a lado!\nUma mais linda que a outra.
4 É um painel pra tirar fotos com o rosto no vao!\nNao pode faltar num ponto turístico!
5 Boas-vindas ao posto de turismo de Alola!\c\nUma das atracoes mais famosas de Alola\né, sem dúvida, o Poké Pelago!\c\nQue tal passar um tempinho lá com alguns\ndos seus queridos Pokémon?
#575
0 Se eu deixar tudo brilhando, eu ganho!\nFazer faxina é como jogar, sabia?
#576
0 A chance de encontrar um Pokémon Brilhante\né de cerca de 1 em 4.000!
1,2 =Nome da desenvolvedora.
#577
0 Fundacao Aether
#578
0 Tem ideias para jogos anotadas aqui!\nQue tal dar uns toques pessoais?
#579
0 Será que a gente também devia lutar pra\nimpedir as maldades da Equipe Skull?
1 Aqueles palhacos da Equipe Skull...\nMachucam Pokémon como se fosse divertido!
2 Aqui na Fundacao Aether, trabalhamos pra\najudar a proteger Pokémon feridos.
3 O que será que deixa um Pokémon feliz?\nAliás, o que é felicidade?\c\nPra mim, basta ter amigos pra sair pra comer\ne me divertir junto com eles.
4 Mais Água Fresca? Ainda?!\nSeus PS já devem estar no máximo!
5 =Vocalizacao de Pokémon.
6 Os folhetos falam sobre a Fundacao Aether.
#580
0 Vai ao Laboratório de Pesquisa Dimensional,\nnao vai?\c\nQualquer um adivinharia.\nAfinal, lá em cima só tem isso!
1 Vai ao Laboratório de Pesquisa Dimensional,\nnao vai?\c\nSe queria ver a professora, deu azar.\nEla acabou de sair. Tente outra hora!
2 Pesquisa dimensional, hein?\c\nIsso me lembra uma história que ouvi sobre\num Pokémon raro que usa anéis pra se\r\nteletransportar pelo espaco!'''.strip().split('\n#'):
    n,v=part.split('\n',1)
    entries(int(n),v,'story_text')
