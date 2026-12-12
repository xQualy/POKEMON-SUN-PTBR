from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
entries(5,r'''
70 A propósito, você dá apelidos aos seus Pokémon?\c\nSabe, só o Treinador que deu o apelido ao\nPokémon pode mudar esse nome. Mais\r\nninguém.\c\nSe você mandar um Pokémon pra outra pessoa\nnuma troca, ele vai manter o apelido que recebeu.\c\nÉ bom pensar com carinho nos apelidos que\nvai dar aos seus Pokémon.
71 A propósito, você tem salvado seu progresso?\c\nÀs vezes dá uma preguica de parar pra salvar\no jogo, né?\c\nMas é importante. Tente salvar com frequência.
72 A propósito, você tem ido à Praca Festival?\nDá pra se conectar a outros Treinadores a qualquer hora!\c\nE até aparece um ponto de exclamacao pra\navisar quando tem algum evento acontecendo.
73 A propósito, você tem ido ao Poké Pelago?\c\nMeus Pokémon estao passando os dias numa\nilha bem longe de mim.\c\nEspero que estejam se divertindo por lá...
74 A propósito, você está usando o Pokévisor?\c\nCom ele, dá pra registrar todos aqueles\nmomentos inesquecíveis.\c\nÉ tao bom poder guardar pra sempre nossas\nlembrancas mais queridas.
75 A propósito, você está usando o Pokécuidado?\c\nSempre que pego um Pokémon novo,\nfaco questao de cuidar muito bem dele.\c\nFico incomodado quando eles se sujam na batalha.\nPasso todo o meu tempo livre cuidando deles.
76 A propósito, você tem montado em Stoutland?\c\nDá pra achar todo tipo de coisa nas costas\ndesse Pokémon.\c\nQuando monto em Stoutland, me empolgo tanto\nque até perco a nocao do tempo.
77 A propósito, tem visto Vídeos de Batalha?\c\nAdoro batalhar, entao peguei gosto por gravar\ne assistir aos vídeos.\c\nJá virei a noite fazendo isso e acabei\nchegando atrasado aqui no trabalho!
78 A propósito, você tem dado uma olhada no\nseu Passaporte de Treinador?\c\nBate uma saudade quando vejo todos os\ncarimbos que juntei no meu.\c\nAcho que sou meio sentimental.
79 A propósito, tem usado a Conexao Rápida?\c\nQuando tem muitos amigos por perto, nem\nsempre dá pra saber com quem você vai se conectar.\c\nMas a conexao é rápida mesmo,\nentao acaba sendo muito prática.
80 A propósito, tem visitado o Bercário Pokémon?\c\nDizem que, se deixar um Pokémon macho e\numa fêmea que se dao bem por lá durante\r\num tempo, às vezes você encontra um Ovo.
81 A propósito, tem juntado Pokéfeijoes?\c\nTem gente que dá aos Pokémon e tem quem\ntorre os graos pra fazer café.\c\nÉ um alimento com muita história aqui em Alola.\c\nParece que hoje em dia os melhores Pokéfeijoes\nsao os do Poké Pelago do Mohn.
82 Quando a gente chega à minha idade,\ncomeca a pensar muito nas coisas.\c\nDizem que tempo é dinheiro, mas o tempo\ntem um valor todo seu.\c\nAfinal, nao há dinheiro que compre mais\ntempo pra gente, né?\c\nO presente é mesmo um presente. Depois\nque passa, nao dá pra ter de volta.
83 Abri esta cafeteria porque hoje em dia todo\nmundo vive ocupado, sempre na correria.\c\nEspero que as pessoas possam vir aqui e\nrelaxar, nem que seja só um pouquinho.
84 Hoje em dia é fácil se comunicar com gente\ndo mundo inteiro.\c\nMas lembre que existem diferentes fusos\nhorários pelo mundo.\c\nOu seja, na terra do Treinador com quem\nvocê está conversando, o relógio pode estar\r\nmarcando uma hora bem diferente.\c\nDependendo do horário em que você tentar\nse comunicar com outros Treinadores, pode\r\nser mais fácil encontrar gente de um país\r\nem particular.
85 O tempo que passou nao volta mais.\nE também nao tem ninguém vendendo tempo\r\npor aí.\c\nÉ por isso que o tempo é tao importante\npra todos nós.\c\nQuando você se atrasa pra um compromisso,\né como roubar o tempo da outra pessoa.\c\nEu vivia chegando atrasado aos encontros com\nminha mulher. E como ela puxava minha orelha!
86 O tempo é igual pra todo mundo.\c\nSeja brincando lá fora ou dormindo de papo\npro ar, o tempo continua passando.\c\nVocê é quem decide como usar o seu. Lembre\nque tempo perdido com prazer nao é tempo perdido.
87 Como os veículos facilitam a vida!\c\nVocê chega aonde quer ir muito mais rápido\ndo que se tivesse que ir a pé pra todo lado.\c\nQuando digo que facilitam a vida, quero dizer\nque fazem a gente ganhar muito tempo.
88 Todo dia nasce o sol, banha o mundo em luz.\c\nA gente cresce forte sob o brilho que reluz.\c\nToda noite a lua vem, brilha sem fazer ruído.\c\nO silêncio nos abraca, nenhum coracao aflito.\c\nFui eu que escrevi esse poema. A gente até\nse acostuma a ver o sol e a lua brilhando lá\r\nno alto, mas é bom lembrar de agradecer.
89 Antigamente, contavam os meses pela lua\ne os dias pelo sol.\c\nO sol e a lua sempre foram essenciais pro\nnosso modo de vida.
90 O pequeno planeta em que vivemos gira em\ntorno do sol...\c\nE a lua gira em torno do nosso planeta...\c\nEi, já parou pra pensar em torno de quê\ngira a sua vida?
91 A propósito, você tem usado a Praca Festival?\c\nA qualquer hora dá pra se conectar com alguém\ne passar um tempinho em companhia.\c\nNao acha uma maravilha tudo o que dá pra\nfazer na Praca Festival?
92 Dá pra disputar batalhas Pokémon com amigos\nou com gente que você nem conhece.\c\nÀs vezes a batalha esquenta tanto que a gente\nperde completamente a nocao do tempo.
93 Quem vive em movimento tem mais tempo do\nque quem fica parado.\c\nParece uma charada, mas é um fato científico.\c\nDesde que aprendi isso, penso com mais\ncuidado em como gasto meu tempo.
94 Você ganhou Pokéfeijoes!
95 Ah, você já deu aos seus Pokémon\n@ @{Pokéfeijao|Pokéfeijoes}.
96 Pokéfeijoes deixam os Pokémon felizes.\nAcho que vou te dar um presente!
97 Quando o desafio das ilhas apertar,\nexperimente dar Pokéfeijoes aos seus Pokémon.
''','story_text')
