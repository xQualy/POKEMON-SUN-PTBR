"""Story continuation: Ultra Beast encounter, Ula'ula, and Malie Library."""
from story_batch import put
from text_codec import make_branch

put(186,{
0:r'Você veio...\c\nde outro mundo?[VAR 0114(0014)]',
1:'Brr-rrr-rrr...',
2:r'Dona Samina, afaste-se!\nEssa coisa... tem algo errado com ela![VAR 0114(0007)]',
3:'Pobre criatura...[VAR 0114(0014)]',
4:'Brr-rrr-rrr!',
5:r'[VAR TRNAME(0000)].\c\nConsegue distrair essa coisa?\nPreciso tirar a dona Samina daqui...[VAR 0114(0007)]',
6:r'Aquele buraco...\nAquele Pokémon...\r\nO que será que sao?[VAR 0114(0016)]',
},preserved=(1,4))
put(187,{
0:'A criatura nao identificada desapareceu...',
1:r'Entao é verdade...\nAinda preciso daquele Pokémon.\r\nPreciso recuperá-lo.[VAR 0114(0014)]',
2:r'O quê?\nDona Samina, você disse alguma coisa?[VAR 0114(0007)]',
3:r'A criatura que acabamos de ver era,\nsem dúvida, uma Ultracriatura...\c\nUm ser desconhecido de outra dimensao\nque surge de repente da Ultrafenda...[VAR 0114(0014)]',
4:r'Parecia estar sofrendo...\nComo se doesse estar neste lugar estranho...\c\nNao suporto ver isso acontecer!\nVou salvá-la. E vou amá-la![VAR 0114(0014)]',
5:r'Obrigada... aos dois...\nMuito obrigada![VAR 0114(0014)]',
})
put(188,{
0:r'Lara.\c\nEstes dois ainda estao no meio\ndo desafio das ilhas, nao estao?\c\nPor favor, leve-os à próxima ilha.[VAR 0114(0014)]',
1:'S-sim! Imediatamente, senhora![VAR 0114(0016)]',
2:r'Vou verificar se nenhum dos nossos\npobres Pokémon se feriu.\c\nE preciso falar com o senhor Faba\nsobre o que exatamente houve lá embaixo.[VAR 0114(0014)]',
3:r'E, é claro...\c\nTerei que comecar a preparar a fundacao\npara nossa mais nova e talvez maior missao:\r\na protecao das Ultracriaturas![VAR 0114(0014)]',
4:'Entao levarei vocês dois à Ilha Ula’ula.[VAR 0114(0016)]',
})
put(189,{
0:r'Nunca pensei que fosse ver\na Ultrafenda de verdade na vida...\c\nTemos que contar pra professora Burnet\nna próxima vez que encontrarmos ela![VAR 0114(0007)]',
1:r'Nao sei se o que aconteceu\npode mesmo ser chamado de acidente, mas...\r\nAcho que é melhor contarem a ela.\c\nEnfim, foi um prazer conhecer vocês dois.\nAceitem isto como lembranca da visita.\c\nAlgumas malasadas para Hau...[VAR 0114(0016)]',
2:r'Isso! Malasadas Grandes! Demais!\c\nNao é incrível como as malasadas ficam\nainda melhores quando a gente come junto?[VAR 0114(0007)]',
3:r'Sim... Acho que entendo o que quer dizer.\c\nA comida fica sempre mais gostosa quando\ncompartilhamos com quem amamos.\c\nE para você, [VAR TRNAME(0000)],\numa MT do golpe Psíquico...[VAR 0114(0016)]',
4:r'Espero que os dois tenham aventuras\nmaravilhosas no desafio das ilhas.[VAR 0114(0016)]',
5:r'Vamos ter, sim!\nValeu, dona Lara![VAR 0114(0007)]',
})
put(190,{
0:'Ah...',1:'Meu coracao ainda tá acelerado, sabe?',
2:r'A Ultrafenda existe mesmo...\nE as Ultracriaturas também!',
3:'O mundo é grande demais...',
4:r'Aposto que vamos descobrir ainda mais\ncoisas novas na próxima ilha!',
5:r'Vamos precisar de toda a energia possível.\nHora de comer!',
6:'Quer uma malasada?',
7:r'Ahhh! Bom demaaaais!\nPoxa, já comi tudo!',
})
put(191,{
0:r'Terra à vista!\c\nBeleza!\nDe volta à terra firme![VAR 0114(0007)]',
1:r'A Ilha Ula’ula é totalmente diferente\nde Melemele e Akala, né?![VAR 0114(0007)]',
2:r'Tive uma ideia, [VAR TRNAME(0000)]!\nVamos batalhar![VAR 0114(0007)]',
3:'Claro',4:'Por quê?',
5:r'Quero que meus Pokémon respirem\nbem fundo esse ar novo!\c\nRelaxa. Primeiro vou deixar\nnossas duas equipes prontas pra batalha.[VAR 0114(0007)]',
6:r'Ufa! Essa batalha me deixou sem folego!\nAssim nao dá pra respirar o ar daqui![VAR 0114(0007)]',
7:r'Temos que encontrar o professor, né?\nOnde era mesmo? No Jardim de Malie?[VAR 0114(0007)]',
9:r'Por que ele quer encontrar a gente num jardim?\nVamos descobrir quando chegar lá, né?[VAR 0114(0007)]',
10:'Você chegou à Ilha Ula’ula, '+make_branch('GENDBR',0x00FF,'garotao','garota esperta')+r'!\nIsso significa uma nova Pokédex de ilha, zz-zzt!\c\nOs novos Pokémon que vai descobrir aqui\nsó dependem de você, [VAR TRNAME(0000)]! Zzzt![VAR 0114(0035)]',
})
put(192,{
0:r'Ouvi dizer que servem chá\nem algum lugar do Jardim de Malie...\c\nVou comecar a procurar pela ponte.\nQue tal você procurar pelas bordas do jardim?[VAR 0114(0007)]',
1:r'Ah!\nProfessor Kukui![VAR 0114(0007)]',
2:r'E ai!\c\nO que houve com vocês dois?\nSeus olhos estao brilhando mais hoje.\r\nAconteceu algo especial?[VAR 0114(0005)]',
3:'Aconteceu, sim!',4:'Só uma coisa INCRÍVEL!',
5:r'Professor! Você tem que ouvir isso!\c\nA Ultrafenda abriu bem na nossa frente,\ne tem Ultracriaturas lá mesmo!\r\nConta pra professora Burnet também![VAR 0114(0007)]',
6:r'Uau! Vocês viram a Ultrafenda\ne uma Ultracriatura? Isso é incrível mesmo!\c\nMais um motivo pra treinar bastante\nno desafio das ilhas, hein?[VAR 0114(0005)]',
7:r'Quem sabe um dia todos nós possamos\natravessar a Ultrafenda![VAR 0114(0005)]',
8:r'Muito bem! Sua próxima prova é no Monte Hokulani!\c\nVocês podem ir de onibus.\nÉ só ir ao ponto na Rota 10, beleza?[VAR 0114(0005)]',
9:r'Podem ir sem mim, professor.\c\nTenho um encontro marcado numa loja de malasadas!\c\nVisitar todas elas é meu próprio\ndesafio das ilhas, né?[VAR 0114(0007)]',
10:r'Entendido, meu chapa!\c\nVou esperar no ponto de onibus, [VAR TRNAME(0000)],\naté você estar com tudo pronto![VAR 0114(0005)]',
11:'Ei, [VAR TRNAME(0000)], você sabia?[VAR 0114(0007)]',
12:'Claro',13:'Sabia o quê?',
14:'Eu nem terminei a pergunta ainda.[VAR 0114(0007)]',
15:r'Tem um observatório no Monte Hokulani!\c\nE você sabe o que fazem\nnum observatório, né?\c\nEspero que saiba, porque eu nao faco ideia.[VAR 0114(0007)]',
16:'Agora fui![VAR 0114(0007)]',
})
put(193,{
0:r'[VAR TRNAME(0000)]!\nFaz tempo que nao vejo você por aqui.\c\nMas você nao ia encontrar\no professor no Jardim de Malie?[VAR 0114(0006)]',
1:r'[VAR TRNAME(0000)]?\nPosso perguntar uma coisa?[VAR 0114(0006)]',
2:'Pew?',9:'Quer ir às ruínas?',10:'É sobre Nebby?',
11:r'Sim. Quero levar Nebby às ruínas de Ula’ula,\nmas elas ficam no meio de um grande deserto.\r\nNao quero pedir tanto a você.[VAR 0114(0006)]',
12:r'Agora pretendo visitar a Biblioteca de Malie.\c\nQuero procurar um livro lá.\nTalvez você possa me ajudar?[VAR 0114(0006)]',
13:r'Sei que a biblioteca fica em algum lugar\naqui na cidade de Malie...\r\nAté eu devo conseguir achá-la. Eu consigo![VAR 0114(0006)]',
14:'Pew!',
},preserved=(2,14))
put(194,{
0:r'[VAR TRNAME(0000)]...\c\nDesculpe...\nAcabei me perdendo de novo...[VAR 0114(0006)]',
1:r'Fiquei andando sem saber onde estava\naté entrar na loja de roupas...\c\nAi vi uma roupa e disseram que era\na última do estoque, entao comprei...\c\nMesmo achando que nunca teria coragem\nde usar uma roupa dessas... Ah...[VAR 0114(0006)]',
2:'Pew...',
3:r'Mas a moca da loja me disse\nonde fica a biblioteca!\r\nEntao acho que acabou sendo bom.\c\n...Mesmo que a biblioteca fosse logo depois\nda loja. Era só eu ter continuado andando.[VAR 0114(0006)]',
4:'Ne-e-eh!',5:'Aai?![VAR 0114(0006)]',
6:r'[VAR TRNAME(0000)].\nHá quanto tempo![VAR 0114(000B)]',
7:r'Parece que seu desafio das ilhas vai bem.\nIsso deve agradar aos tapu.[VAR 0114(000B)]',
9:'Entao, [VAR TRNAME(0000)], quem é esta?[VAR 0114(000B)]',
10:r'Ah! Olá...\nMeu nome é Lílian.[VAR 0114(0006)]',
11:r'Desculpe se Mudsdale assustou você.\c\nNao parece que está fazendo as provas.\nO que anda fazendo?[VAR 0114(000B)]',
12:r'Ah. Na verdade, estou estudando as ruínas\ndos tapu. Por... vários motivos pessoais.[VAR 0114(0006)]',
14:r'Bem, é uma bela iniciativa.\c\nTerei prazer em mostrar o caminho\nquando você quiser ir.\c\nMinha Mudsdale aqui é forte que só.\nEla leva duas pessoas sem dificuldade.[VAR 0114(000B)]',
15:'Obrigada pela oferta.[VAR 0114(0006)]',
16:r'Mas vamos visitar a Biblioteca de Malie\nprimeiro, já que estamos aqui?[VAR 0114(0006)]',
},preserved=(2,4))
put(195,{
0:r'O livro que procuro é muito antigo.\c\nEle reúne mitos e lendas antigas\nde que a professora Burnet me falou...[VAR 0114(0006)]',
1:r'Essas histórias parecem indicar que os\nPokémon Lendários de Alola vieram de outro mundo.[VAR 0114(0006)]',
})
put(196,{
0:r'Deve ser um livro muito valioso. Nao sei\nse poderei tirá-lo da biblioteca...[VAR 0114(0006)]',
1:'É isto que você procura, princesa?[VAR 0114(0030)]',
2:'Dê uma lida![VAR 0114(0030)]',
3:'A-ah. Claro...[VAR 0114(0006)]',
4:r'Bem...\nO título é A Luz de Alola.\r\nVou... hum... ler em voz alta, pode ser?[VAR 0114(0006)]',
5:r'O céu vazio se partiu,\num vao onde nada havia se abriu.\nDe lá, uma única fera surgiu:\na fera que o sol devora.\c\nO rei de Alola se curvou\ndiante da fera, que como o sol brilhou.\nOs guardioes das ilhas a enfrentaram,\nmas, ao fim, foi ela quem triunfou.\c\nEntao a fera que devora o sol\nfez sobre a linhagem dos reis a luz brilhar.\nEntao a fera vitoriosa trouxe\na dádiva da natureza a tudo abencoar.\c\nFera do sol e fera da lua.\nDa uniao delas, nova vida nasceu:\num herdeiro frágil em Alola,\nque os guardioes das ilhas poupariam da luta.\c\nOs antigos reis deram gracas\na Solgaleo ao som da flauta.\nDois tons soaram pelo altar:\num par perfeito que nunca mais soaria.',
6:r'O céu vazio se partiu,\num vao onde nada havia se abriu.\nDe lá, uma única fera surgiu:\na fera que a lua invoca.\c\nO rei de Alola se curvou\ndiante da fera, que toda a luz do céu roubou.\nOs guardioes das ilhas a enfrentaram,\nmas, ao fim, nenhum deles triunfou.\c\nEntao a fera que traz a escuridao\ncobriu de sombras a linhagem dos reis.\nAssim a fera vitoriosa marcou o caminho\npara tudo aquilo que chegasse ao fim.\c\nFera do sol e fera da lua.\nDa uniao delas, nova vida nasceu:\num herdeiro frágil em Alola,\nque os guardioes das ilhas poupariam da luta.\c\nOs antigos reis deram gracas\na Lunala ao som da flauta.\nDois tons soaram pelo altar:\num par perfeito que nunca mais soaria.',
7:r'Nao é ótimo?\nTodos os livros do meu pai sao ótimos![VAR 0114(0030)]',
8:r'O quê? Sim, é muito bom.\nMas, quando você diz seu pai...\r\nEste livro nao é... muito antigo?[VAR 0114(0006)]',
9:r'Sim, ele pertencia ao meu pai.\c\nSei que nao parece, mas minha família\nera praticamente da realeza.[VAR 0114(0011)]',
10:r'Tive que trazer todos os livros dele para cá,\npara que os Pokémon nao os estragassem.[VAR 0114(0011)]',
11:r'Também posso contar várias outras histórias\nantigas de Alola! Quer ouvir?[VAR 0114(0011)]',
12:r'Bem... seria maravilhoso!\nEu adoraria ouvir.[VAR 0114(0006)]',
13:r'Acho que vou ficar aqui...\nMas sei por que você veio a Ula’ula.\c\nVai encarar outra prova, nao é,\n[VAR TRNAME(0000)]? Boa sorte.\c\nLi que só se chega à prova do tipo Elétrico\nde Ula’ula com o onibus da Rota 10.[VAR 0114(0006)]',
14:r'Ah!\nVocê está fazendo as provas!\c\nEstá a poucos passos\nda prova do Monte Hokulani!\c\nBom, alguns passos e uma viagem de onibus.\nPode pegá-lo na Rota 10.[VAR 0114(0011)]',
15:r'Ah! [VAR TRNAME(0000)]!\nEu nao esqueci...\c\nVocê veio concluir as provas de Ula’ula, nao é?\nBoa sorte![VAR 0114(0006)]',
16:r'Ah, [VAR TRNAME(0000)]!\nJá concluiu sua próxima prova?\c\nOuvi dizer que tem uma prova\nbem no topo do Monte Hokulani.[VAR 0114(0006)]',
17:r'Ela parece uma princesa de verdade, nao acha?\nToda cheia de babados e cheirosa...[VAR 0114(0011)]',
})
put(197,{
0:r'Qual é a desse ponto de onibus?!\nEsse treco é pequeno, mas pesa um monte![VAR 0114(0031)]',
1:r'Mas esse ponto de onibus vai ficar\nno estilo lá na nossa mansao![VAR 0114(0032)]',
})
put(198,{
0:r'Que foi? Nunca viu alguém pegar\num ponto de onibus pra levar?[VAR 0114(0031)]',
1:r'Ei! Tá tentando roubar nosso ponto de onibus?\nVai procurar o seu, ouviu?![VAR 0114(0032)]',
2:r'Droga, perdi? Agora meu parceiro vai te encarar.\nÉ assim que a Equipe Skull vive, pode crer.[VAR 0114(0032)]',
3:r'Até os fortes a gente vai encarar!\nMas de pé nao dá pra ficar![VAR 0114(0031)]',
4:r'Pensa nos motoristas! Se levarmos o ponto,\ntodos eles vao poder ficar de boa![VAR 0114(0032)]',
5:r'Ah, cansei disso! Vou voltar pra vida boa\nlá na mansao! Humpf![VAR 0114(0032)]',
})
put(199,{
0:'[VAR TRNAME(0000)]![VAR 0114(0005)]',
1:r'O que houve? Uns caras da Equipe Skull\nacabaram de passar correndo por mim, hein?\c\nQueria que eles desafiassem a Liga\nem vez de ficarem aprontando toda hora...[VAR 0114(0005)]',
2:'A Liga?',3:'Desafiar o quê?',
4:r'Ho-ho! Logo você descobre!\nÉ só esperar, parceiro.[VAR 0114(0005)]',
5:r'Mas uma coisa de cada vez.\c\nPra subir o Monte Hokulani,\no melhor é pegar o onibus.\c\nEle vai nos lancar até o topo\ntao rápido quanto um Gancho Celeste![VAR 0114(0005)]',
6:r'Faz um favor? Vai ver no ponto\nquando o próximo onibus chega.[VAR 0114(0005)]',
},preserved=(0,))
put(200,{
1:r'Boas-vindas ao Expresso Exeggutor!\c\nNosso histórico de seguranca é de matar!\nVamos, vamos. Pode subir!',
2:r'Mas nao se preocupe: levo você com vida!\nNao sou nenhum Exeggutor! He he...',
3:r'Obrigado por viajar no Expresso Exeggutor!\c\nChegamos ao topo do Monte Hokulani!',
4:r'Obrigado por escolher o Expresso Exeggutor!\nQuer descer até o ponto no sopé?',
5:r'Boas-vindas ao Expresso Exeggutor!\c\nNosso histórico de seguranca é de matar!\nVamos, vamos. Pode subir!',
6:r'Certo! Entao vou ficar aqui vegetando.\nMe dê um toque quando quiser ir, tá?',
})
