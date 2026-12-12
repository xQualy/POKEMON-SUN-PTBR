"""Source-specific drafts for map text and trade messages; inspected trainer names."""
from workbench import read, apply, bank_path
from text_codec import parse_string, control_signature, inspect_branches
from text_policy import normalize_text


def put(bank, texts, preserved=(), reason=None):
    rows = read(bank_path('game_text', bank))['records']
    updates = []
    for ident, target in texts.items():
        row = rows[ident]
        if row['status'] != 'pending':
            continue
        target = normalize_text(target)
        old, new = parse_string(row['source']), parse_string(target)
        assert control_signature(old) == control_signature(new), (bank, ident)
        inspect_branches(new)
        update = {'id': ident, 'source': row['source'], 'target': target}
        if ident in preserved:
            assert target == normalize_text(row['source']), (bank, ident)
            update.update(status='preserved', reason=reason or 'Nome proprio ou marcador literal preservado apos leitura em contexto.')
        updates.append(update)
    apply('game_text', bank, updates)
    print(bank, 'Applied:', len(updates))


MAP = {
2:'Para onde quer voar?',
3:'Voar para [VAR 01B6(0000)]?',
4:'Vai voar para [VAR LOCATION(0000)]?',
5:'Sim',
6:'Nao',
7:'Nao pode chamar Charizard aqui.',
8:'Ilha Melemele',
9:'Ilha Akala',
10:'Ilha Ula’ula',
11:'Ilha Poni',
12:'Paraíso Aether',
13:'[VAR LOCATION(0000)]',
14:'Regiao de Alola',
15:r'Um ponto popular de encontro dos moradores. Até pessoas de\noutras cidades visitam esta praia na Cidade de Hau’oli.',
16:r'O movimentado centro da cidade, onde se encontra de tudo,\ndesde artigos de moda até guloseimas populares.',
17:r'Um porto de onde se parte para as outras ilhas.\nRecebe muitas pessoas e embarcacoes.',
18:r'Uma área entre a Cidade de Hau’oli e a Rota 1.\nOs ventos do sul trazem um leve cheiro de sal.',
19:r'Este belo caminho repleto de plantas liga a Vila Iki,\nao norte, à Cidade de Hau’oli, ao sul.',
20:'Centro Pokémon',
21:'Agencia de Turismo',
22:'Shopping',
23:'Loja de Roupas',
24:'Salao',
25:'Terminal de Balsas de Melemele',
26:'Escola de Treinadores',
27:'Laboratório de Pesquisa Pokémon',
28:'Sua Casa',
29:'Loja de Malasadas',
30:'Base Aether',
31:'Motel de Estrada',
32:'Bufe de Batalha',
33:'Delegacia de Hau’oli',
34:'Prefeitura de Hau’oli',
35:'Terminal de Balsas de Akala',
36:'Hotel Tide Song',
37:'Laboratório de Pesquisa Dimensional',
38:'Grande Hotel Hano',
39:'Megamercado Thrifty',
40:'Domo da Batalha Real',
41:'Terminal de Balsas de Ula’ula',
42:'Biblioteca de Malie',
43:'Sushi High Roller',
44:'Centro Comunitário de Malie',
45:'Casa Aether',
46:'Delegacia da Cidade de Po',
47:'Bercário Pokémon',
48:'Observatório de Hokulani',
49:'Usina Geotérmica',
50:'Loja Flutuante',
51:r'Um caminho íngreme na montanha, cercado de rochas,\nonde vivem muitos Pokémon pássaros.',
52:r'Um caminho que leva ao norte da Ilha Melemele. É famoso\ncomo local de treinamento dos Treinadores da ilha.',
53:r'Um dos locais mais belos da Ilha Melemele.\nFoi eleito uma das 100 melhores paisagens de Alola.',
54:r'Este mar fica cheio de moradores de Melemele, Pokémon\nlocais e turistas durante o ano inteiro.',
55:r'Uma vila antiga que transmite suas tradicoes há geracoes.\nOs moradores daqui sao próximos de Tapu Koko.',
56:r'Uma trilha montanhosa que leva às ruínas sagradas.\nO ar fresco daqui é muito agradável na pele.',
57:r'As ruínas que consagram Tapu Koko, um dos espíritos da terra.\nDizem que a vida é posta à prova aqui.',
58:r'Um grande monte formado pela atividade de um vulcao\nsubmarino. É famoso pela cavidade central aberta ao céu.',
59:r'Pessoas e Pokémon da Ilha Melemele compartilham a vida\ne, neste lugar, também compartilham túmulos há geracoes.',
60:r'Um lugar onde flores amarelas crescem em abundancia.\nAqui se coleta o néctar do qual Oricorio adora se alimentar.',
61:r'Uma caverna que liga o Prado de Melemele à Baía de Kala’e.\nSeu interior tem o cheiro salgado do mar.',
62:r'Um campo de Frutas com solo macio. É o orgulho e a alegria\ndo mestre das Frutas local.',
63:r'Uma caverna com grande variedade de plantas. A luz que\nentra por cima cria uma paisagem de tirar o folego.',
64:r'Uma rota que liga a Cidade de Heahea à Vila Paniola.\nO toque suave da natureza está por toda parte.',
65:r'Uma rota sinuosa com muitas bifurcacoes e desníveis.\nÉ um grande desafio para quem viaja a pé.',
66:r'Uma rota simples e reta que corta o centro da Ilha Akala.\nTambém é conhecida como “Rua Reta”.',
67:r'Uma rota que leva ao Parque do Vulcao Wela.\nO calor do vulcao faz qualquer um suar.',
68:r'Uma rota à beira-mar com belas vistas. É um ponto popular\npara encontros, frequentado por muitos casais e Pokémon.',
69:r'Uma rota curta que os Diglett locais fizeram com as forcas\nque lhes restaram após escavar o Túnel de Diglett.',
70:r'O maior de todos os resorts da regiao de Alola.\nO hotel fica lotado com um ano de antecedencia.',
71:r'A praia junto ao Grande Hotel Hano, no Grande Resort Hano.\nArremessar Pyukumuku é um bico popular por aqui.',
73:r'Uma vila no centro da Ilha Akala, cercada de ranchos\ne pastagens para o gado.',
74:r'Considerada a “porta de entrada” da Ilha Akala, esta cidade\nvaloriza os visitantes e os recebe com muito carinho.',
75:r'O grande portao da entrada causa uma impressao única.\nÉ uma cidade de comerciantes, repleta de lojas.',
76:r'Uma grande avenida que cresceu tanto gracas ao Domo da\nBatalha Real que parece uma rua de uma cidade.',
77:r'Um lugar onde ficam as memórias de pessoas e Pokémon.\nMuitos vêm de outras ilhas para visitar este cemitério.',
78:r'O rancho administrado em conjunto pelas pessoas\ne pelos Pokémon que vivem na Vila Paniola.',
80:r'Uma montanha com caminhos íngremes e terras áridas.\nHá um local de prova no topo.',
81:r'O melhor ponto de pesca da regiao de Alola. Sua sequencia\nde cachoeiras lembra campos de cultivo em terracos.',
82:r'Uma floresta tropical densa.\nÉ famosa por produzir ingredientes para pratos deliciosos.',
83:r'As ruínas que consagram Tapu Lele, um dos espíritos da terra.\nDizem que a vida nasce aqui.',
84:r'Um trecho gramado no extremo sul da costa de Akala.\nVai da Colina Memorial até as Ruínas da Vida.',
86:r'Diglett e pessoas trabalharam juntos para terminar\nde escavar este túnel há vários anos.',
87:r'Um dos melhores resorts da regiao de Alola.\nTodos comentam sobre este hotel cinco estrelas.',
88:r'Um caminho com clareiras e muitos ninhos de Pokémon.\nLeva à estrada que vai até o topo do Monte Hokulani.',
89:r'Uma das rotas que ligam a Cidade de Malie à natureza\nao redor. Esta leva a uma trilha montanhosa acidentada.',
90:r'Um pequeno trecho de praia na costa sul da Ilha Ula’ula.\nUm lugar bastante isolado e pouco acolhedor.',
91:r'Uma rota que muitos consideram um lugar para descansar\nantes de enfrentar o Deserto de Haina.',
92:r'Os restos de uma vila que teria sido destruída pelo tapu\nda ilha quando o povo despertou sua ira.',
93:r'Uma rota aquática na costa oeste da Ilha Ula’ula.\nAs pessoas costumam contar com Pokémon para atravessá-la.',
94:r'Os Treinadores descansam um pouco no Centro Pokémon daqui\nantes de seguir para o Prado de Ula’ula.',
95:r'A chuva forte nunca para de cair nesta rota.\nEste caminho sempre parece causar inquietacao.',
96:r'Uma rota cheia de rochedos acidentados que desafiam\nqualquer um que tente atravessá-la.',
97:r'Um deserto escaldante além da Rota 13.\nOs Treinadores costumam se perder neste labirinto abrasador.',
98:r'Uma rota antiga que leva a um local de prova.\nSua praia é famosa pela singular areia preta.',
99:r'Um lugar onde flores vermelhas crescem em abundancia.\nAqui se coleta o néctar do qual Oricorio adora se alimentar.',
100:r'Uma cidade cercada de muros que parecem tocar o céu.\nEla é ocupada pela Equipe Skull.',
101:r'Uma cidade com clara influencia oriental em seu desenho.\nA arquitetura daqui é singular.',
103:r'Um jardim bem cuidado no centro da Cidade de Malie.\nO grande lago em seu interior parece lembrar algo...',
104:r'Uma montanha adequada para observar as estrelas.\nHá um observatório no topo.',
105:r'A montanha onde fica a Usina Geotérmica. Sua producao\nsupre quase toda a necessidade elétrica da Ilha Ula’ula.',
106:r'As ruínas que consagram Tapu Bulu, um dos espíritos da terra.\nDizem que a vida cresce aqui.',
107:r'Um lugar que parece ter ligacao com os Pokémon Lendários\nde Alola. O lago forma um círculo perfeito.',
108:r'Um lugar que parece ter ligacao com os Pokémon Lendários\nde Alola. O lago forma um círculo perfeito.',
109:r'A montanha mais acidentada e fria da regiao de Alola.\nUm grande projeto de construcao está em andamento aqui.',
110:r'Uma mansao abandonada por um certo cidadao rico.\nÀs vezes, também a chamam de “Castelo Suspeito”.',
111:r'O local da primeira loja do Megamercado Thrifty.\nDizem que ela foi destruída pelo tapu da ilha.',
113:r'Um centro de pesquisa para observar e estudar\nvários fenomenos do espaco.',
114:r'O lugar onde será decidido quem é o Treinador mais\npoderoso da regiao de Alola. Em breve!',
115:r'Um lugar onde flores roxas crescem em abundancia.\nAqui se coleta o néctar do qual Oricorio adora se alimentar.',
116:r'A entrada da Ilha Poni.\nEla se conecta à Vila do Povo do Mar.',
117:r'Um caminho antigo até o Grande Canion de Poni. Poucas\npessoas e Pokémon ainda tentam viver nas ruínas daqui.',
118:r'A costa sul da Ilha Poni, onde ondas violentas\ncastigam a praia sem piedade.',
119:r'Um caminho natural que serpenteia entre muitas árvores.\nLeva ao lado leste da Ilha Poni.',
120:r'As planícies que levam ao norte da Ilha Poni.\nDaqui também sai um caminho para o Prado de Poni.',
121:r'A costa nordeste da Ilha Poni, onde a água cristalina\nfaz dela um local popular para apreciar a vista.',
122:r'Um caminho difícil que leva à Árvore de Batalha.\nEstá cheio de Treinadores fortes.',
123:r'A vila de um povo errante que mora em navios.\nTodos parecem adorar viver livres e sem amarras.',
124:r'O caminho mais desafiador da Ilha Ula’ula. As subidas\ne descidas deste canion superam as de qualquer outro.',
125:r'Um altar que dizem ter forte ligacao com o Pokémon\nLendário retratado no folclore local.',
126:r'Um altar que dizem ter forte ligacao com o Pokémon\nLendário retratado no folclore local.',
127:r'As ruínas que consagram Tapu Fini, um dos espíritos da terra.\nDizem que a vida encerra sua jornada aqui.',
128:r'Uma caverna que leva às profundezas da terra.\nNao se sabe como ganhou o nome de “determinacao”.',
129:r'É um paraíso para Exeggutor!\nEsta ilha foi designada como uma reserva especial.',
130:r'O campo de batalha sagrado dos Treinadores\nmais fortes da regiao de Alola.',
131:r'Uma VLFS, ou “estrutura flutuante muito grande”.\nAqui ficam os centros de pesquisa da Fundacao Aether.',
133:r'Um cabo famoso por sua Usina de Reciclagem,\nadministrada em conjunto por pessoas e Pokémon.',
134:'Centro de Restauracao de Fósseis',
135:'Restaurante Flutuante',
136:'Relembrador de Golpes',
137:'Apagador de Golpes',
138:'Tutor de Golpes',
139:'Avaliador de Nomes',
140:'Loja de Ervas',
143:'Megamercado Thrifty (Local Abandonado)',
}

TRADE = {
0:r'Depositando [VAR PKNICK(0000)] no GTS!\nAté mais, [VAR PKNICK(0000)]!',
1:'[VAR PKNICK(0000)] foi retirado.',
2:'Você voltou, [VAR PKNICK(0000)]!',
3:r'Depositando [VAR PKNICK(0000)] no GTS!\nAté mais, [VAR PKNICK(0000)]!',
4:'[VAR PKNICK(0002)] veio do GTS!',
5:r'Enviando [VAR PKNICK(0000)] para [VAR TRNAME(0001)].\nAté mais, [VAR PKNICK(0000)]!',
6:r'Devolvendo [VAR PKNICK(0000)] para [VAR TRNAME(0001)].\nAté mais, [VAR PKNICK(0000)]!',
7:'[VAR TRNAME(0001)] enviou [VAR PKNICK(0002)].',
8:r'Cuide bem de [VAR PKNICK(0002)]!\n',
9:r'[VAR TRNAME(0001)] enviou [VAR PKNICK(0002)].\n',
10:'Você voltou, [VAR PKNICK(0002)]!',
}


if __name__ == '__main__':
    names = read(bank_path('game_text', 99))['records']
    assert len(names) == 205
    put(99, {r['id']: r['source'] for r in names}, preserved=range(205),
        reason='Nome proprio de Treinador da Arvore de Batalha preservado apos leitura da lista e confronto com as escolhas editoriais do glossario; nao e frase descritiva.')
    put(100, MAP, preserved=(13, 43))
    put(101, TRADE)
