from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
for part in r'''1
0 Este é o balcao da Batalha Real!
1 Quer disputar uma Batalha Real?
2 Em que categoria quer competir?
3 Quer disputar uma Batalha Real\nna categoria Hiper?
4 Quer disputar uma Batalha Real\nna categoria Mestre?
5 Na Batalha Real, quatro Treinadores levam\ntrês Pokémon cada um ao ringue para uma\r\nbatalha de todos contra todos!\c\nOs outros três Treinadores no ringue sao seus\nadversários. Seu objetivo é superar todos\r\neles e conquistar a vitória.\c\nA partida termina assim que os três Pokémon\nde um dos Treinadores desmaiam e ele nao\r\npode mais batalhar.\c\nVence quem estiver em primeiro lugar no\nmomento em que a batalha terminar.\c\nA classificacao depende de quantos Pokémon\nvocê derrotou e quantos ainda tem de pé.\c\nQuanto mais Pokémon derrotar e menos dos\nseus desmaiarem, mais pontos você ganha.\c\nSe dois Treinadores empatarem na soma desses\ndois fatores, vence aquele que derrotou mais\r\nPokémon.\c\nSe o empate continuar, vence quem tiver a\nmaior soma de PS restantes.\c\nTente derrubar o maior número possível de\nPokémon dos adversários e evite que os seus\r\ndesmaiem!\c\nAgora que já passamos por todas as regras,\nvou perguntar de novo...
6 Entao escolha os Pokémon que deseja\nusar na batalha.
7 Eu sou o Royal Mascarado!\c\nOuvi falar do seu empenho aqui no Domo da\nBatalha Real e fiquei com vontade de te enfrentar!\r\nVamos nessa! Uhu!
8 Parece que está tudo pronto para a batalha.\nPor aqui, por favor.
9 Entao esperamos ver você de novo!
10 Valeu o esforco de hoje!
11 Parabéns pela vitória!\c\nVocê se esforcou muito hoje, @.\nVocê e @!
12 Na próxima batalha, você sobe para a\ncategoria Super, @!
13 Na próxima batalha, você sobe para a\ncategoria Hiper, @!
14 Na próxima batalha, você sobe para a\ncategoria Mestre, @!
15 Agora que você venceu na categoria Mestre,\nvou te dar um carimbo especial!
16 Receba os PB que ganhou na batalha.
17 Você recebeu @ PB!
18 Esperamos você na próxima Batalha Real!
19 Ah, foi divertido demais!\nVamos repetir a dose qualquer dia!
20 Vou participar
21 Agora nao
22 Quero saber mais
23 Agora que chegou ao topo da Batalha Real,\nvocê sente que já pode dominar um novo\r\nestilo de batalha...
#2
3 ... ... ...\c\nPor algum motivo, esse cheiro traz uma\nestranha sensacao de conforto...
26 Parece que algo caiu das patinhas de Stufful...
29 Parece que algo caiu da pata de Meowth...
#3
0 É uma árvore de Frutas!
1 Um Pokémon estava comendo as Frutas\ne saltou na sua direcao!
2 Ainda há Frutas debaixo da árvore!
#4
1 Um livro ilustrado de Alola\nPikachu, Pyukumuku e Slowpoke se preparam\npara sair em jornada pelo desafio das ilhas.\nMas os preparativos sao tao divertidos e\ncansativos que eles nem chegam a sair de casa!
2 Como curar seus Pokémon\nSe seus Pokémon estiverem feridos ou com\nalgum problema de status, leve-os a um\nCentro Pokémon ou use os remédios\nadequados!
3 Como ativar Habilidades\nMétodo 1. A Habilidade pode ser ativada quando\no Pokémon entra na batalha. Nesse caso, o\nefeito dura enquanto o Pokémon permanecer\nem campo.\c\nMétodo 2. A Habilidade pode ser ativada quando\no Pokémon recebe um ataque do adversário.\n\nMétodo 3. A Habilidade pode ser ativada quando\no Pokémon está fora de batalha.
4 A origem da regiao de Alola\nAs ilhas de Alola se formaram com as erupcoes\nde vulcoes submarinos há muito, muito tempo.\nOs Pokémon chegaram às ilhas voando, nadando\nou levados pelo vento e passaram a viver aqui.
5 Quantos golpes Pokémon existem?\nAté a data em que este livro foi escrito,\nos estudiosos já haviam identificado mais de\n600 golpes diferentes que os Pokémon podem\nusar em batalha.\c\nNo entanto, cada Pokémon só consegue se\nlembrar de até quatro golpes por vez.\nPara aprender um quinto golpe, precisa\nesquecer um dos que já conhece.\c\nTambém vale lembrar que os Pokémon podem\naprender golpes de muitas maneiras diferentes.\nAinda temos muito a descobrir sobre a relacao\nentre os Pokémon e seus golpes.
6 A classificacao dos golpes Pokémon\nPodemos dividir os golpes em três grandes\ncategorias. Há golpes físicos, golpes especiais\ne, é claro, golpes de status.\c\nGOLPES FÍSICOS\nAtacam o adversário e causam dano com base\nno Ataque do Pokémon que usa o golpe e na\nDefesa do Pokémon atingido.\c\nGOLPES ESPECIAIS\nAtacam o adversário e causam dano com base\nno Ataque Especial do Pokémon que usa o golpe\ne na Defesa Especial do Pokémon atingido.\c\nGOLPES DE STATUS\nTêm efeitos que nao consistem em atacar\ndiretamente outro alvo na batalha.'''.strip().split('\n#'):
    n,v=part.split('\n',1)
    entries(int(n),v,'story_text')
