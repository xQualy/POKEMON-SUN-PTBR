from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_series import series
series(104,r'''96 É sério?!\nJá acabou?!|Isso! A vitória é sua!
100 Quero ajudar como Guia do Teste.\nMas nao vou te dar a vitória de bandeja!|Enchi a mochila de Pokémon,\npulei de lá pra cá e vim parar aqui!|Opa, parece que recebi a visita da derrota!|Também já viajei por toda parte. Sei bem como\no desafio das ilhas deve parecer divertido!
104 Sou Pescador.\nEm resumo, sou alguém que pesca Pokémon!|Nao suporto cair no anzol!|Quem pesca pode ser chamado de Pescador\nou de mestre do anzol.
110 A pesca é um caminho...\c\nAlém de vencer o Pokémon, é preciso\nvencer a si mesmo.|Posso até vencer a mim mesmo, mas pelo visto\nperdi para você!|Por mais que o Pokémon se debata,\nespero com calma até aparecer o “!”.
113 É só lancar a linha que aparece algum trouxa\nquerendo batalhar...\r\nDigo, algum Treinador morde a isca!|Será que o trouxa aqui fui eu?|Ter uma Vara de Pesca é divertido porque dá\npra conhecer Pokémon e Treinadores!|O guardiao do Monte Ten Carat!\nQue alívio encontrar quem me supere!
117 Vou ensinar uns truques pra você fisgar\nPokémon sem falta!|Acho que nem preciso te ensinar truques\nde pesca.|Se nao desistir até pegar alguma coisa,\ncom certeza vai pegar um Pokémon.\c\nNas batalhas Pokémon também é assim.\nSe batalhar até vencer, vai vencer na certa.
120 Sou um Colecionador.\nQuer dizer que coleciono Pokémon.|Me dá, me dá!|Colecionadores sao seres felizes.\c\nMesmo sem os Pokémon que queremos,\nsó de imaginá-los já sorrimos.
129 Uso aplicativos pra pegar dicas de viagem!|Acho que ainda nao peguei o jeito com o Rattata que indicaram.|Ninguém sabe de quem foi a dica, mas parece\nque o Rancho Paniola é mesmo muito bom.|Acho que você precisa treinar seus Pokémon.|Que maravilha!|Se uma Beldade nao tem nada pra te ensinar,\né bom avisar antes.
135 Quando falam no Garoto Anthony, só tem\num em toda a regiao de Alola. Eu!|Você venceu o único de Alola!\nVocê é demais!|Pensando bem, só existe uma pessoa como\nvocê no mundo todo.\r\nEspera aí... Que demais!
141 Sou Criador!\nCuido dos Pokémon e de seus filhotes!|Sou Criador!\nDesculpe pela derrota!|Sou Criador!\nRecomendo o Bercário Pokémon!
147 Pokémon e Treinador unem forcas e formam uma equipe.|Ah! Eu também vou nadar...\nDigo, quero competir junto!|Quero vencer um revezamento de natacao ao lado\ndo meu Pokémon, como colegas de equipe.
150 Boas-vindas à minha mini-ilha.|P-Perdi.\nÉ que eu nao saio do lugar!|Bem, acho que você também pode\nficar aqui na minha mini-ilha.|Nadar exercita o corpo todo!\nÉ a tática dos músculos definidos!|Músculo definido se contrai sozinho.|Músculos também sao importantes pros Pokémon!\c\nQuem decide o golpe da batalha sao os\nmúsculos! O cérebro nem dá palpite!
156 Ah, faaaala sério...\c\nAonde será que posso ir pra ficar a sós\ncom meus Pokémon?|Até que você nao incomoda.\nValeu por animar um pouco as coisas.|Pokémon que nao dizem nada sao a companhia\nperfeita pra mim agora...
159 O charme dos Treinadores de Alola é diferente do de Kalos!|Novos encontros ajudam pessoas e Pokémon\na crescer e amadurecer!|Que legal! Como pensou nesse plano de batalha?\nTem que me contar!
164 Que irritante!|Sequei de vez!|Faltou preparo! Talvez eu tenha colocado\npouca emocao na danca.|A-A-A-Acabaram comigo!|Talvez eu deva pensar mais em mim,\njá que é uma Batalha Real!|Foi uma bela luta e perdi pra valer, é isso aí.\nFoi demais. Estou me sentindo ótimo. Uhu!|Era tanta coisa pra pensar que me atrapalhei...\nmas foi demais!
173 Humpf...\nPerdi o controle da situacao de novo?|Meus sentimentos...\nAcho que nao consegui transmiti-los.
176 Ei, ei, você... Você nao é brincadeira.|Ora, bolas.|Que encanto.
179 Um mais um sao dois, mas também podem\nser três ou quatro.|Nao tenho idade pra fazer conta!|Alguns Treinadores desafiam você em dupla,\ncomo a gente.|Você só tem um Pokémon?\nCom esse número, nao dá pra lutar.
183 Nao vamos perder de jeito nenhum!\nÉ importante sentir que temos forca!|Uma derrota mais outra derrota dá uma derrota em dobro!|As lágrimas que derramamos na derrota\nnos deixam mais fortes.|Você só tem um Pokémon?\nDesculpe, entao nao podemos batalhar.
187 Se você topar, batalhe com a gente!|Minha nossa!|Admiramos Dexio e Sina, a grande dupla\nda regiao de Kalos!|Pra batalhar contra nossa dupla,\nvocê precisa de dois Pokémon!
191 Em dupla dá pra fazer combinacoes que\nninguém consegue fazer a sós!|Combinacoes sao tao difíceis.\nÉ isso que as torna divertidas!|Aqueles dois misteriosos, Sina e Dexio,\nresolvem todo tipo de caso!|Esta batalha Pokémon é de 2 contra 2!\nVocê nao tem Pokémon saudáveis suficientes.
195 Batalhar é a melhor forma de criar Pokémon!|Tudo bem se os Pokémon perderem... desde que\no Treinador aprenda com isso.|Ao criar Pokémon, os Treinadores também crescem.
201 Uma das tarefas do Criador é descobrir e\naprimorar os pontos fortes dos Pokémon.|Quero saber quais sao meus pontos fortes!|Quanto mais você aprende sobre Pokémon,\nmais fascinantes eles ficam!
204 Alola! Sou Caleb. Que tal mostrarmos\nnossos Pokémon um ao outro?|Que legal o seu Pokémon!|Nao ligo de ser Garoto, mas quero que me\nchamem de garoto de bermuda!''')
