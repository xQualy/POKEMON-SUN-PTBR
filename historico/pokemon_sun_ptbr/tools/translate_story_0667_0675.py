from story_batch import put
from workbench import read,bank_path
put(667,{0:r'É uma pedra coberta de gelo.\nParece que só de tocar nela você vai congelar!',1:r'Você estendeu a mao para pegar\no Cristal Z do pedestal!',2:r'Você obteve um Cristal Z do tipo Gelo...\nO Icium Z é seu!'})
put(671,{0:r'Depois de ver como o Pokémon Totem é assustador,\nvocê consegue encarar quase tudo!',
1:r'As ilhas de Alola ficam bem distantes\numas das outras.\c\nSeus pobres Pokémon ficariam exaustos\ncom esse trajeto. É preciso pegar a balsa.',
2:'Whrrr?',3:r'Ah! Uma visita de fora!\c\nFinalmente vou poder dizer aquela frase\nque tanto queria usar...\c\nBoas-vindas à Cidade de Malie!',
4:r'Dois grandes picos se erguem em Ula’ula:\no Monte Hokulani e o Monte Lanakila!\c\nSabia que neva no pico de Lanakila\naté em pleno verao?',5:r'Alola!\nEste é o Terminal de Balsas de Ula’ula!'},preserved=(2,))
t={0:r'Todos podem ler os livros aqui\nna Biblioteca de Malie.',1:r'Ah, sim, Acerola disse que talvez você viesse.\nQuer ler aquele livro antigo de novo?',
4:r'De graca! Dá para ler tudo de graca!\nJuro que moraria aqui se pudesse!\c\nNao quero morrer antes de ler cada palavra\nde cada página de todos os livros do mundo!',
5:r'Ouvi dizer que há um livro nesta biblioteca\nsobre o Pokémon Lendário que dizem ser\r\no próprio sol de Alola.',
6:r'Ouvi dizer que há um livro nesta biblioteca\nsobre o Pokémon Lendário que dizem ser\r\na própria lua de Alola.',
7:'Mrrr...',8:'É um livro para Pokémon!',
9:r'Alola, jovem [VAR TRNAME(0000)]!\c\nJá que está explorando as ilhas durante\no desafio, deve conhecer as variantes\r\nregionais, nao é?[VAR 0114(0034)]',
10:'Exatamente como eu esperava![VAR 0114(0034)]',11:r'É mesmo?\nTalvez sejam mais raras do que pensei...[VAR 0114(0034)]',
12:r'Sim, as variantes regionais...\c\nSurgem quando as influências de uma regiao\nalteram a aparência física e até mesmo\r\no tipo de um Pokémon.[VAR 0114(0034)]',
13:r'Se capturou um Persian daqui, da variante\nregional, eu gostaria muito de vê-lo![VAR 0114(0034)]',
14:r'Ah! Esse é mesmo um Persian de Alola!\c\nOuvi dizer que rostos redondos sao\nconsiderados uma gracinha aqui em Alola!\r\nSerá que isso explica a variante de Alola?\c\nE como os Persian já sao inteligentes antes\nde evoluir, talvez usem a energia extra\r\ngerada na Evolucao para fortalecer\r\ne encorpar o corpo...\c\nQue fascinante e encantador!\c\nE como esta variante de Persian só evolui\ncom muita amizade, já sei que você deve\r\nser um Treinador maravilhoso, jovem![VAR 0114(0034)]',
15:r'Obrigado, [VAR TRNAME(0000)]!\nAceite isto como agradecimento![VAR 0114(0034)]',
19:r'Ah, aquele meu primo de Kanto...\c\nTodos dizem que somos muito parecidos.\nMas ele é o Samuel Carvalho.\c\nFoi ele que me deu esta Pokédex de Kanto\nque levo comigo para fazer comparacoes\r\nenquanto pesquiso aqui em Alola.[VAR 0114(0034)]',
20:r'Sam tem um neto que também é um Treinador\nimpressionante. O garoto se chama Blue.\c\nAté mandei uns Cristais Z para ele,\nentao quem sabe?\r\nTalvez ele venha visitar Alola um dia![VAR 0114(0034)]',
21:r'O quê?! Conheceu meu sobrinho-neto Blue?!\c\nOra, essa é demais!\nO mundo Pokémon é mesmo pequeno![VAR 0114(0034)]'}
for i in (2,3):
 r=read(bank_path('story_text',196))['records'][i+3]
 if r['source']==read(bank_path('story_text',672))['records'][i]['source']: t[i]=r['target']
put(672,t,preserved=(7,))
put(673,{0:r'Tudo bem ainda nao ter grandes conviccoes.\nSó nao tome decisoes precipitadas.',
1:r'É lendo livros realmente ruins\nque se aprende a reconhecer os bons!',
2:r'O Pokémon Lendário e os Tapu\nOs tapu e o Pokémon Lendário travaram\numa grande e terrível batalha, mas nenhum\ndos lados conseguiu vencer o outro.\c\nAo perceber que tinham a mesma forca,\no Pokémon Lendário presenteou os tapu\ncom um grande poder de origem desconhecida.',
3:r'As Divindades Guardias das Ilhas\nOs tapu costumam se fechar em suas conchas\nenquanto absorvem a energia da natureza.\nDepois de muitos anos absorvendo essa energia,\nsuas conchas ficam duras e resistentes.',
4:r'Os Tapu e os Kahunas das Ilhas\nOs tapu escolhem os kahunas de suas ilhas\ne lhes confiam pedras cintilantes especiais.\nQuem observa, porém, nao consegue entender\nos motivos que orientam essa escolha.',
5:r'Os Guardioes e os Reis Antigos\nAntigamente, os tapu comandavam os exércitos\ndos reis de cada ilha. Mas, quando usavam\nseu Poder Z em batalha, causavam grande\ndestruicao pelas ilhas.\c\nPor isso, os tapu deixaram de ajudar\nnas guerras dos humanos.'})
put(674,{0:r'Por que as roupas que quero usar\nnunca sao as que ficam bem em mim?',1:'Bull...',2:r'É menos complicado deixar minha esposa\nescolher o que ela gosta para mim...',3:r'Simples demais! Use tantas cores quanto\num Muk ou vai parecer mais velho!',4:r'Quando pensa que os macacoes foram feitos\npara sujar, nao dá vontade de gostar deles\r\nainda mais?'},preserved=(1,))
put(675,{0:r'Uma vez visitei um restaurante com o mesmo nome\nem Kalos...\c\nHum! De repente deu vontade de tomar chá!',
1:r'Incrível...\nAqui todo mundo se sente milionário!',
2:r'Dhelmise cria redemoinhos para atrair\ne capturar outros Pokémon.\c\nOs pescadores de Alola aprenderam a pescar\nnesses redemoinhos também!',
3:r'Bruxish mete medo até em Pokémon\ncomo Sharpedo!\c\nPor isso, os salva-vidas e Bruxish costumam\nse ajudar nas praias. Juntos, mantêm\r\nas praias seguras.\c\nAh, isso me lembra dos meus tempos\nde juventude na praia...',
4:r'As pias dos Centros Pokémon contêm\nalguns dos componentes curativos\r\nde Comfey.\c\nPor isso cheiram tao bem.',5:'Fff...',6:r'Ufa, que fome...\c\nQual dos combinados Z-Kaiseki devo pedir?'})
