from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_series import series
series(104,r'''210 Lá vou eu!|Acabou!|Nada!
213 E aí?\nO que achou do tamanho da minha área?!|Uau! Um Treinador de grandes proporcoes!|No meu caso, além da área,\no volume também é grande!
216 Eu só perdia, entao saí em viagem\npra me encontrar.|Penso no motivo da derrota, mas nao fico remoendo!|Por mais que você remoa as derrotas,\namanha é um novo dia!
219 Atacar de cima para baixo é tao fácil\nquanto cortar bambu.|Acho que nao soube aproveitar toda a energia\npotencial de estar num lugar alto.|A Habilidade Indefeso faz todos os ataques\nacertarem o alvo!\r\nIsso mesmo, até contra Pokémon usando Voar!
222 Treinador detectado!\nIniciando o ataque!|Uma derrota honrosa!\nPerdi, mas foi revigorante!|Eu tinha subido bem alto...\nQueria achar um jeito de descer.\c\nAgradeco a ajuda!
225 Pesquisa! Pesquisa!\nVou pesquisar os Pokémon!|Apresento o resultado da pesquisa!\nOs Pokémon desta pessoa sao fortes!|O próximo tema de pesquisa é como derrotar\nPokémon fortes.
228 Que delícia de mar e de praia.\nSó de estar aqui, já abro a mente!|Do jeito que estou agora, até aceito perder.|Batalhar por diversao, sem se preocupar\ncom vitória ou derrota, também é bom.
231 Hi, hi... Quer me ajudar\na passar o tempo?|Ah, nao!|Será que você se empolgou um pouco demais?
234 Vento bom! Ondas boas!\nE o melhor de tudo, meu bom humor!|Será que meus Wingull estavam de mau humor?|Quando seus Pokémon usam golpes de bom humor,\né só pegar o embalo!
237 Como foi que você escolheu seu Pokémon\nparceiro? Me conta?|Tenho tantos critérios que fico na dúvida\nna hora de escolher meus parceiros.|Lapras é demais! Que frescor gostoso\nquando monto nas costas dele.
240 O melhor de ser Nadador?\c\nSó levamos nossos Pokémon e mais nada!\nSomos a liberdade em pessoa.|Estou de maos vazias, mas tenho o dinheiro\ndo seu prêmio.|Onde guardamos as Poké Bolas?\nEsse é o mistério dos Nadadores, né?
243 Com meu biquíni ousado, vou atacar com ousadia!|À beira da água, fui por água abaixo!|Biquínis e batalhas Pokémon nao têm nada\na ver uma coisa com a outra.
246 Que Pokémon combina com um túmulo? Vamos\nbatalhar. Quem sabe você descobre.|É mesmo o tipo Fantasma?\nTambém procuro algo inesperado.|Os túmulos de Akala estao aqui há muito tempo...\r\nÉ por isso que este é um ponto turístico.
249 Pensei em dar uma olhadinha nas Ruínas\nda Vida.\r\nMas antes tenho algo a fazer!|Quanta habilidade!|Tapu Lele visita as Ruínas da Vida...\nDizem que esse Pokémon dá vitalidade.
252 Garota Punk dá medo, né?\c\nPode me chamar de Punky, com carinho.|Você é do tipo... que nunca perde a calma, né?|Com esse visual chamativo e esse jeito educado\nde falar, engano e confundo meus adversários.
255 As pessoas nos túmulos dormem pra sempre, né?|Aaah... Está me dando um sono!|Se estao dormindo e nao acordam, é só dar\numa Fruta Chesto pra segurarem.
258 Bom dia!\nOu só “dia”, pra encurtar!|Belo jogo!\nOu só “GG”, pra encurtar!|Valeu por batalhar comigo!\nOu só “vlw”, pra encurtar!
261 Pesco quando acho que vou pegar algo.\nBatalho quando acho que vou ganhar.|Seria bom se bastasse achar que eu ia ganhar\npra ganhar mesmo.|Pesco quando acho que vou pegar algo.\nPesco quando acredito que vou pegar algo.\r\nParece igual, mas tem diferenca.
264 Na forca bruta, o trabalho nao rende!|Sua forca vai além do que imaginei!|Fazer as contas ajuda a aproveitar\nsua forca!
267 Cave um buraco!|Se tivesse um buraco aqui, eu entrava nele!\nQuero cavar um buraco e me esconder!|Cave um buraco! Se eu cavasse, ia querer tapar.\nÉ o que minha alma pede!
270 Em batalhas ou cavando túneis,\nos Pokémon sao incríveis!|Os meus também sao, mas os seus Pokémon...\nQue incríveis!|Esta passagem foi escavada por Diglett.\c\nComo Diglett nos deixa usá-la também,\ncuidamos dela em sinal de gratidao!
273 Comer bem, dormir bem... e aí é hora\nde uma boa batalha!|Já chega!\nNao consigo mais lutar.|Os Pokémon de um Treinador nao crescem\nse ficam largados por aí.\c\nJá eu, é só comer que cresco naturalmente...\npara os lados.
276 Você cria Pokémon?|Será que criar, além de cuidar, também é\nrevelar talentos?|As subidas e descidas do rancho fortaleceram\nas pernas dos meus Pokémon!\c\nAcho que quem mais precisa de exercício sou eu...
279 Ei, desafiante! Venha ver meus pequenos.|Como você cresce depressa.\nQue maravilha!|Treinador e Pokémon sao como pais e filhos!\nSó de vê-los alegres, a gente fica feliz!
282 Olhe o brilho na cabeca dos meus Pokémon!|Meus Pokémon sao fofos até quando perdem!|Nao resisto a fazer carinho na cabeca deles!\c\nSabia que alguns Pokémon até batem aqui\nse você levantar a mao?
285 Vivo disputando batalhas justas com Pokémon\ne Treinadores.\r\nAfinal, o que é ser Pescador...?|Alegria quando fisgo...\nTristeza quando escapa...|A vida tem altos e baixos...\nÉ o que penso olhando a boia...\c\nPosso pescar Pokémon raros nas pilhas\nde pedras de onde saem bolhas...
288 É tolo quem danca...\ne tolo quem só olha!|Meu estomago está gritando “é urgente”!
291 Tudo bem por mim.\nJá cansei de comer pratos sofisticados.
293 Argh, que humilhacao...\nBom, pelo menos coma à vontade.
295 Essa entrada já encheu a barriga.
297 Que pena! Só você vai se alimentar\ndessa comida com uma cara tao boa.
299 Eu?! Vou voltar a ser um Criador comum!
301 Argh! Primeiro eu perco, depois me ligam do trabalho!
303 Essa agitacao toda me deu mais fome\nque o necessário!
309 Adeus, minha comidinha gostosa...
311 O que é “sobrevivência du mais ápitu”?
313 O-O quê?!\nErrei nos cálculos!
315 Quêêê?!
317 Ganhando ou perdendo, o preco é o mesmo...
319 Buá!!\nPrendi a respiracao a batalha inteira!
322 Ei, mano! Quando eu luto, nao era pra perder!|Nao sei se te interessa, mas aquela placa de onibus\npesa quase tanto quanto Golem!|Você veio com Kukui...\nParece que ele trouxe um bom Treinador.|Entendi.\nBom trabalho... eu acho.|Você, você!|Humpf! Agora nem eu me aguento!|Se atacar pela frente nao dá certo, e por trás...?\nTenho muito em que pensar!|Quem fica de vigia precisa ter forca pra hora H!''')
