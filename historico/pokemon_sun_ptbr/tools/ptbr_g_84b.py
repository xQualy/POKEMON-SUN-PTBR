from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
for part in r'''84
90 Este lugar me lembra a regiao de Johto.\nDigo, a Cidade de Malie. Sabe como é? Zzt?
91 Agora vamos à Biblioteca de Malie? Zzz-zzt...\nBom, aprender um pouco nao vai te fazer mal!
92 Lílian nao disse que ia estar lá em cima, zzz?\nOu será que ando ouvindo coisazzz?
93 A Rota 10 está cheia de Pokémon!\nQue tal conhecer alguns? Zz-zz-zzt!
94 Quando é que o Expresso Exeggutor vai chegar?\nSerá que tem alguma pista no ponto? Zzrt?
95 O Observatório de Hokulani fica no alto do\nMonte Hokulani. Lá em cima o ar é limpinho, zzz!
96 Melhor ir com Molayne, hein? Veja o que o\nObservatório de Hokulani tem de bom, zzz.
97 Esse teste que “Soffy” e “Mozao” inventaram...\nConfesso que fiquei no escuro! Zz-zz-zz!
98 O professor voltou pro Jardim de Malie?\nVá atrás dele pra entregar a máscara! Zzt!
99 Você passou no teste do... hehe... “Soffy”, né?\nEntao tá esperando o quê? Bora explorar!
100 Passando pela barricada do capitao, vamos\nfinalmente sair na Rota 12!
101 Confesso que adoro um bom Mudsdale!\nTem cara de forte e resistente, né? Zzzt!
102 Será que a Vila Tapu tem a ver com OS tapu?\nOs guardioezzz das ilhas?
103 Casa Aether? É mais uma parte da Fundacao\nAether? Se nao for, eu engulo minha Dex, zzz!
104 O teste de Acerola é o próximo desafio!\nVamozzz sair e acabar logo com isso!
105 Tá, o próximo local de teste me dá arrepios.\nZzz-zzz... Precisa mesmo entrar aí?
106 Tá! Tá bom! Vamos nessa! Vamos entrar!\nAinda dá medo, mas vamozzz comecar o teste!
107 Mais um teste vencido! Zzt-zzt!\nAgora vamos nessa. A Casa Aether nos espera!
108 Será que Yungoos está bem? Precisamos achá-lo!\nMeus circuitozzz nao aguentam tanto estresse!
109 A mal-afamada Cidade de Po... Dá um medinho,\nmas pelo jeito vamos ter que procurar lá, zzz!
110 Está infestado de Recrutas da Equipe Skull!\nCuidado por aqui, meu chapa, zzz!
111 Tenho um mau pressentimento, zzz... Parece\nque tem algo ruim no coracao da Cidade de Po...
112 Acertou aquele teste maluco! Que cabeca!\nEu sabia! Agora, pro quarto do chefe, zzz!
113 Viva! Você derrotou o detestável Guzma!\nAgora vamozzz sair daqui!
114 Vamozzz atrás de Acerola!\nTemos que voltar pra Casa Aether!
115 Gladio marcou no Terminal de Balsas da Cidade\nde Malie, né? Vamozzz voando pra lá!
116 Zmmm... Sinto um poder estranho e imenso vindo\nde Nanu! Cuidado se for enfrentar esse cara!
117 Com cuidado, hein... Agora pro elevador!\nChegamozzz até aqui juntos!
118 Zmmm! Se já está tudo pronto, fale com Gladio.\nParece que ele dá as ordenzzz por aqui!
119 Deram aos laboratórios secretos os nomes de...\nLaboratório Secreto A e B? Isso nao é bom, zzz...
120 Parece que vamos pro Laboratório Secreto B!\nNunca pensei que ia dizer isso... Zzzrt...
121 Melhor ler todos os documentos que achar...\nVai saber se vamos conseguir voltar aqui, zzz?
122 Atrás de Hau! Nao deixe ele nos deixar pra trás!\nMexa esse par de pézoes humanos!
123 Precisamos voltar pro elevador! Depressa!\nEstamozzz perto de algo grande!
124 Gladio! Hau! Cadê vocês?!\nÉ pra gente cuidar disso juntos, né?!
125 Pra encontrar Samina, temos que chegar à\nentrada no 1º andar antes que seja tarde, zzz!
126 Zzz-zzt! Será que Lílian está com Samina?\nFoi isso que a senhora Lara disse, né?
127 Mandou bem! Que coragem!\nVocê venceu Guzma! Agora vamozzz achar Samina!
128 Epa! Era pra ir atrás de Samina ontem, zzz!\nEla deve ter ido mais pra dentro!
129 A-aquela Samina... Ela me dá muito medo...\nNem todo humano é assim, né? Zzz?
130 Já descansou? Tem energia pra mais?\nVamozzz sair e ver o que nos espera!
131 Todo mundo está esperando onde os barcos\natracam! Vamozzz sair daqui!
132 Vila do Povo do Mar? É aqui, entao, zzz?\nHum. Parece que vale a pena dar uma volta!
133 Continue batendo perna na Ilha de Poni!\nUma coisa é certa. Tem muito pra explorar, zzz!
134 Zrrmmm? Estou captando sinaizzz de mais\ngente e Pokémon nos Campos de Poni...
135 As Ruínas da Esperanca ficam depois da Costa\ndas Ondas de Poni! Tomara que sejam alegres, zzz...
136 Vamos entrar... nas Ruínazzz da Esperanca...\nSerá que lá a esperanca nasce ou acaba?
137 Olhe esses músculos! Forca! Empurre! Vai!\nMachamp vai nos levar por essas ruínazzz!
138 Zzt! Nao deixe Hapu sumir na poeira!\nDe volta à Vila do Povo do Mar, já!
139 Se queremos uma carona com o povo do mar,\né melhor falar com o chefe deles! Zzt!
140 O que será que tem lá no fim da Ilha de\nExeggutor? É pra lá que vamozzz!
141 Eu explorava a Ilha de Exeggutor o dia todo!\nVamozzz achar mais daqueles cabecudos gigantes!
142 Lílian correu na frente! Pra onde ela foi?\nE, hum... ela ainda se perde o tempo todo?
143 O Grande Canion de Poni fica subindo pelo\nCaminho Antigo de Poni, onde Hapu mora, zzz.
144 Posso confessar uma coisa? Na verdade...\nAdoro aquela pose da Equipe Skull! Zz-zz-zzt!
145 De volta à luta! Ou melhor, ao canion! Zzt!\nEspero que tenha se preparado pro grande teste de Hapu.
146 O Grande Canion de Poni é de arrepiar,\nmas temos que atravessar! Zzt!
147 Tudo bem, @{garotao|mocinha}? Ainda tem folego?\nNao desista agora! Vamozzz conseguir!
148 Lílian também está dando tudo de si, né?\nEla tá pegando fogo! Acho ela um arrazzzo!
149 Nao vamos deixar Lílian brilhar mais que nós!\nBora se mexer também! Zz-zz-zzzt!
150 Tem um teste no Grande Canion de Poni?\nZrrmm... O canion inteiro já nao é um teste?
151 Que teste é esse no Grande Canion de Poni?\nNao lembra um pouco o de Ilima, zzz?
152 Mais um teste vencido! Mas acho que o teste\nde verdade vai ser seguir daqui em diante, zzz!
153 Eita! Olhe só o tamanho dessa escadaria!\nSe subir tudo, você chega ao altar, zzz!
154 Chegou a hora! Você e Lílian precisam tocar\nas flautazzz ao mesmo tempo!
155 Sem Nebby aqui com a gente, nao dá pra\nabrir uma Ultrafenda. Esqueceu, zzz?
156 A Liga Pokémon deve ficar bem lá no topo\ndo Monte Lanakila! Brr-rrr-zrrr-zzzr...
157 De todas as montanhas de Alola, o Monte\nLanakila tem fama de ser a mais difícil de subir...
158 Zzzzzzzzt! Vai lá! Conquiste o título da Liga!\nEstou com você desde o início. Sei que consegue!
159 Zzrm? Uma batalha contra Nebby, hein?\nDê o seu melhor e prove seu valor como Treinador!
171 Ainda tem muito Pokémon incrível pra descobrir\nna regiao de Alola! Zzz-zzt!
172 Ouvi dizer que uns Treinadores de dar medo\ncostumam se reunir na Ilha de Poni... Zzt?
173 Ahhhh, é... Nao ouvimos algo sobre umas\nUltracriaturas aparecendo por Alola?
174 *boceeejo*\nPuxa, estou um trapo hoje... Nem sei por quê...
175 Que saudade de Hau. Também sente falta dele?\nPodíamos levar umas malasadas pra ele um dia.
176 Estava pensando em Lílian, zzz...\nSerá que ela ainda está na forma com Poder Z?
177 Alola! Alola! Zzz-zzz-zzzt!\nEsta regiao é melhor que uma caixa de máquinas!
178 Certeza que nao tem um Cristal Z pra mim?\nJá inventei um monte de Movimentos Z maneiros!
179 Estou aqui viajando, zzz...\nIndo... voltando... viajando sem parar, zzz...
180 Belo dia pra registrar Pokémon!\nAdoro o cheirinho de Dex pela manha!
181 Zzrt?! Estou sentindo... Ooooh-ho-ho, eu sinto!\nA presenca de um Pokémon que nunca vimos!'''.strip().split('\n#'):
    n,v=part.split('\n',1)
    entries(int(n),v,'game_text')
