"""Story continuation: Ultra Space, Lusamine's rescue, and Nebby's farewell."""
from story_batch import put
from text_codec import make_branch
from workbench import read, bank_path, apply

for bank in (321,322,324,325,329):
    row=read(bank_path('story_text',bank))['records'][0]
    assert row['source']=='n/a'
    if row['status']=='pending':
        apply('story_text',bank,[{'id':0,'source':'n/a','target':'n/a','status':'preserved',
            'reason':'Marcador n/a isolado em banco de uma entrada; indica conteudo nao aplicavel, sem fala a localizar.'}])

put(323,{
0:r'Nebby...\nA-ainda bem... você está bem...\c\nPor favor, nunca mais faca isso!\nFiquei tao preocupada![VAR 0114(0006)]',
1:r'Nunca imaginei que tocar as flautas\ndaria tanto poder a você...\c\nOu faria você evoluir para o Pokémon Lendário![VAR 0114(0006)]',
2:'La-leeeooo!',3:'Mahiiiiina!',
4:r'Em tudo que li...\c\nNunca achei nem uma pista de que você\npoderia evoluir para o Pokémon Lendário...[VAR 0114(0006)]',
5:'Por favor, Solgaleo...[VAR 0114(0006)]',
6:r'Nao...\c\nNebby. Por favor.\nPreciso ver minha mae![VAR 0114(0006)]',
7:'Por favor, Lunala...[VAR 0114(0006)]',
8:r'Nao...\c\nNebby. Por favor.\nPreciso ver minha mae![VAR 0114(0006)]',
9:'La-liooonaaaaaa!!!',10:'Mahina-peeea!!!',
},preserved=(2,3,9,10))
put(326,{
0:r'Que... surpresa.\nÉ mais bonito do que eu imaginava...\c\nMas o ar é tao denso aqui...\nQuase... dói respirar...[VAR 0114(0006)]',
1:'Tem razao...',2:'Está com medo?',
3:r'Acha que as Ultracriaturas\nsao mesmo Pokémon?\c\nJá nem sei como chamá-las...[VAR 0114(0006)]',
4:r'Nao sei...\c\nNebby evoluiu, estou em outro mundo...\nAconteceu tanta coisa...[VAR 0114(0006)]',
5:'Devemos ir...[VAR 0114(0006)]',
6:'La-a-a liona-a-a!!',7:'Mahina-a-a pe-a-a-a!!',
8:'O que foi?[VAR 0114(0006)]',
9:'Está dizendo que precisa ficar ai?[VAR 0114(0006)]',
10:'La liona!',11:'Mahina pea!',
12:r'Eu... agradeco muito por me trazer aqui,\nNebby. Obrigada!\r\nAcho que preciso seguir sozinha daqui em diante.[VAR 0114(0006)]',
13:'La-lionaaa!',14:'Mahina-peeeaaa!',
15:'Quer voltar ao seu mundo?',16:'Quer ir ao Ultraespaco?',
},preserved=(6,7,10,11,13,14))
put(327,{
0:r'Sou o chefe da Equipe Skull e nunca\ntive medo de nada nem de ninguém. Vivo\r\nfazendo as pessoas terem medo de MIM!\c\nEntao escutem o que o temido Guzma vai dizer...[VAR 0114(0017)]',
1:'Vocês sao idiotas![VAR 0114(0017)]',
2:r'Como foi que conseguiram chegar\na este lugar?\c\nNao faco ideia de como, mas aqui estao vocês.[VAR 0114(0017)]',
3:r'É tudo escuro aqui... Nao sei o que tá\nacontecendo, mas tem criaturas por toda parte...\c\nTentei capturar uma daquelas coisas...[VAR 0114(0017)]',
4:r'Mas ela me possuiu!\c\nFoi ai que aconteceu! Meu corpo, minha mente...\nTudo saiu do controle,\r\ne eu nao podia fazer nada![VAR 0114(0017)]',
5:r'Parecia que eu tinha virado outra pessoa.\nFinalmente senti medo! Foi aterrorizante![VAR 0114(0017)]',
6:r'Sou o chefe da Equipe Skull e nunca\ntive medo de nada nem de ninguém, mas...[VAR 0114(0017)]',
7:r'Aquela mulher... tá em outro nível!\nEla passou de todos os limites![VAR 0114(0017)]',
8:r'Perdeu a cabeca por essas Ultracriaturas.\c\nNao dá pra conversar, nem fazer ela entender...\nEla perdeu o juízo...[VAR 0114(0017)]',
9:r'Isso nao muda nada.\nAinda preciso ir![VAR 0114(0006)]',
})
put(328,{
0:r'Vejam...\nO mundo das minhas Ultracriaturas...\c\nUm mundo onde só existe\no amor entre Nihilego e eu.\c\nTao belo... Tao delicioso...\nEste é o verdadeiro paraíso![VAR 0114(0014)]',
1:r'E mesmo assim, vocês!\c\nPor que continuam me importunando?!\nEstou farta de vocês. Completamente farta!\c\nQuem disse que podiam vir ao mundo\nperfeito e belo das minhas criaturas e meu?[VAR 0114(0014)]',
2:r'Pense no que está dizendo!\nE o senhor Guzma?\r\nNao se importa com o que acontece com ele?[VAR 0114(0006)]',
3:r'Vá embora.\c\nNao preciso de você aqui...\c\nNao preciso mais de você![VAR 0114(0014)]',
4:r'Olhe em volta! Veja o mundo belo\na que finalmente cheguei!\c\nQuer que eu volte para aquele mundo?\nVeio me incomodar por isso?\r\nNem você pode ser tao burra![VAR 0114(0014)]',
5:r'Você sempre faz isso...\nComo fazia no Paraíso Aether...\r\nSó pensa em si mesma e no que quer...[VAR 0114(0006)]',
6:r'O quê...?\c\nE por que nao deveria?![VAR 0114(0014)]',
7:r'Posso viver aqui, num mundo cheio\napenas das coisas que amo!\c\nE vou viver aqui![VAR 0114(0014)]',
8:'Nao me importa se você é minha filha ou nao![VAR 0114(0014)]',
9:'Nao me importa se foi leal a mim ou nao![VAR 0114(0014)]',
10:r'Nao me importa se é\no Pokémon mais raro do mundo ou nao![VAR 0114(0014)]',
11:r'Se nao tem beleza para merecer\nmeu amor, eu nao PRECISO de você![VAR 0114(0014)]',
12:r'Isso mesmo! Só preciso que existam\nno meu mundo as coisas que quero comigo!\r\nTodo o resto só me incomoda![VAR 0114(0014)]',
13:'Eu é que estou farta de você, mae![VAR 0114(0006)]',
14:r'Filhos...\c\nFilhos nao sao meras COISAS\nque pertencem aos pais!\c\nPokémon nao sao meras COISAS com que\num Treinador pode fazer o que quiser![VAR 0114(0006)]',
15:'Eu estou viva![VAR 0114(0006)]',16:'Cosmog está vivo![VAR 0114(0006)]',
17:'Nao somos coisas para você colecionar![VAR 0114(0006)]',
18:r'Nao fomos feitos para você jogar fora\nquando se cansar de nós![VAR 0114(0006)]',
19:r'Isso é terrível, mae!\nVocê é terrível![VAR 0114(0006)]',
20:r'Terrível? Eu?\c\nEm que sou diferente de um Treinador Pokémon,\ncomo essa sua “amizade” ai?\c\nO que faz com um Pokémon que nao pode usar?\nVocê o tira da equipe como bem entende.[VAR 0114(0014)]',
21:r'Chega dessa conversa inútil, Lílian!\c\nNunca vou perdoar você\npor roubar Cosmog de mim. Nunca![VAR 0114(0014)]',
22:r'Quando era pequena, ouvia tudo\nque eu dizia, sem questionar.\r\nPor um tempo, até você foi adorável para mim![VAR 0114(0014)]',
23:r'Mas você mudou.\nFicou feia.\c\nDesde que conheceu '+make_branch('GENDBR',0x00FF,'esse garoto','essa garota')+r', [VAR TRNAME(0000)]...\nE aprendeu a desafiar sua própria mae!\c\n[VAR TRNAME(0000)]!\nSeu Treinadorzinho detestável!\c\nComo ousa invadir este mundo\nfeito para Nihilego e para mim?\c\nÉ intolerável!\c\nCom o poder de Nihilego, vou mostrar\ncomo errou ao vir aqui![VAR 0114(0014)]',
})
put(330,{
0:'Mae!',1:'Mae!',2:'Lílian...',3:'... ... ...',4:'Heh...',
5:'Quando você... comecou a ficar bonita?',
},preserved=(3,4))
put(331,{
0:r'A-ajude a gente!\nPor favor, Solgaleo![VAR 0114(0006)]',
1:r'A-ajude a gente!\nPor favor, Lunala![VAR 0114(0006)]',
})
put(332,{
0:'La-liooonaaaaaa!!!',1:'Mahina-peeea!!!',
2:r'E agora?!\nO que tá acontecendo?!\r\nJusto quando a coisa estava ficando boa![VAR 0114(0017)]',
3:'Tem tantos Nihilego!!![VAR 0114(0006)]',
},preserved=(0,1))
put(333,{
0:r'Fiquei preocupada e subi. E o que encontro?\nO Pokémon Lendário...\r\nE um buraco estranho no céu.[VAR 0114(000B)]',
1:'Mas fico aliviada de ver que estao todos bem![VAR 0114(000B)]',
2:'Hapu![VAR 0114(0006)]',3:'Minha mae está...?[VAR 0114(0006)]',
4:r'Você ai, grandalhao.\nCarregue a senhora, pode ser?\c\nEla está fraca, mas nao parece\nter se machucado gravemente.\r\nDevemos levá-la para tratamento imediato.[VAR 0114(000B)]',
5:r'Hein?\c\nAh...[VAR 0114(0017)]',
6:r'[VAR TRNAME(0000)]... você foi muito bem ao orientar\nLílian, mesmo ela nao sendo Treinadora.[VAR 0114(000B)]',
7:r'E você também deu o melhor, Lílian.\nEsperaremos vocês lá embaixo.\r\nQuando puderem, venham nos encontrar.[VAR 0114(000B)]',
8:'O-obrigada... Hapu...[VAR 0114(0006)]',
9:r'Solgaleo...\c\nSó queria ajudar você\na voltar para casa...\r\nMas foi você quem me ajudou, tantas vezes...[VAR 0114(0006)]',
10:r'Lunala...\c\nSó queria ajudar você\na voltar para casa...\r\nMas foi você quem me ajudou, tantas vezes...[VAR 0114(0006)]',
11:r'Obrigada...\c\nMuito obrigada![VAR 0114(0006)]',
12:'La-a-a!!!',13:'Mahina-a-a!!!',14:'O que foi?[VAR 0114(0006)]',
15:'Posso adivinhar o que está tentando dizer?[VAR 0114(0006)]',
16:r'Você...\c\nQuer continuar viajando junto com\n[VAR TRNAME(0000)] e comigo... É isso?[VAR 0114(0006)]',
17:'La-leo-o-ohhh!!!',18:'Mahina-a-ahhh!!!',
19:r'Parece que acertei!\c\nÉ claro que sim...\nAfinal... estamos juntos há tanto tempo.\c\nSomos uma família agora, nao é?\nÉ claro que sei como você se sente![VAR 0114(0006)]',
20:r'Porque sinto o mesmo!\c\nConhecemos tantas pessoas\nviajando pelas ilhas de Alola:\c\nO professor Kukui e a professora Burnet...\c\nO kahuna Hala e seu neto Hau...\c\nE, claro, a pessoa que apareceu para salvar\nvocê quando aqueles Spearow atacaram...\r\nNosso grande herói, [VAR TRNAME(0000)].\c\nE tantas outras pessoas também...[VAR 0114(0006)]',
21:r'Nao sei como é o mundo de onde veio,\nmas Alola também é maravilhosa!\r\nÉ claro que quer conhecer tudo!\c\nÉ como o kahuna Hala disse...\c\nVocê pode ir a tantos lugares, conhecer\ntantos Pokémon e pessoas,\r\ne sua vida será mais rica por isso![VAR 0114(0006)]',
22:'La-liona-a-ahhh!!!',23:'Mahina-a-ahhh!!!',
24:r'Mas nao comigo...\c\nNao sou Treinadora, Nebby.\nNao posso levar você às aventuras que quer.\r\nNao posso dar as batalhas intensas que você quer.[VAR 0114(0006)]',
25:r'[VAR TRNAME(0000)]...\c\nQuero que enfrente Nebby como só um Treinador faz.\nE dê a ele uma bola para chamar de lar.[VAR 0114(0006)]',
26:r'Sei que é isso que Nebby quer...\c\nEle nao quer que esta jornada com você termine.\nE quero que realize esse desejo dele![VAR 0114(0006)]',
27:r'Aqui, [VAR TRNAME(0000)].\nUse isto.\c\nComprei algumas Poké Bolas, por precaucao...\nCaso algum Treinador precisasse...[VAR 0114(0006)]',
28:r'Solgaleo...\c\nNao...\c\nNebby.\c\nNebby, agora seu lugar é com [VAR TRNAME(0000)].\n'+make_branch('GENDBR',0x00FF,'Ele','Ela')+r' vai criar você.\c\nComo pais devem criar seus filhos.\n'+make_branch('GENDBR',0x00FF,'Ele','Ela')+' agora será '+make_branch('GENDBR',0x00FF,'seu pai','sua mae')+'.[VAR 0114(0006)]',
29:r'Lunala...\c\nNao...\c\nNebby.\c\nNebby, agora seu lugar é com [VAR TRNAME(0000)].\n'+make_branch('GENDBR',0x00FF,'Ele','Ela')+r' vai criar você.\c\nComo pais devem criar seus filhos.\n'+make_branch('GENDBR',0x00FF,'Ele','Ela')+' agora será '+make_branch('GENDBR',0x00FF,'seu pai','sua mae')+'.[VAR 0114(0006)]',
30:r'Talvez eu nao tenha feito nada por você,\nNebby... mas fico feliz por ter te levado naquele dia.\c\nEntao vá com [VAR TRNAME(0000)] e conheca o mundo!\c\nEnfrente Pokémon fortes em batalhas\nnas quais possa usar todo o seu poder.\c\nConheca outros Treinadores que facam\nseu coracao dancar de emocao...\c\nÉ esse o mundo que [VAR TRNAME(0000)]\npode compartilhar com você![VAR 0114(0006)]',
31:r'Sendo você, [VAR TRNAME(0000)]...\nSei que posso confiar que criará bem meu Nebby.\r\nCuide bem dele![VAR 0114(0006)]',
32:r'E eu... vou até minha mae.\c\nPreciso ver por mim mesma se ela vai ficar bem.[VAR 0114(0006)]',
33:r'Nebby!\c\nNao fique tentando escapar\nda sua Poké Bola como fazia\r\ncom a minha Bolsa![VAR 0114(0006)]',
34:r'E... nao esqueca que agora você é forte.\nCuidado para nao machucar ninguém sem querer\r\naté se acostumar com sua forca![VAR 0114(0006)]',
35:r'E... nao pode sair correndo para outro\nmundo a qualquer hora, sem avisar ninguém!\r\nVai deixar [VAR TRNAME(0000)] preocupado![VAR 0114(0006)]',
36:r'Tudo bem...\nAgora eu vou...\r\nDesta vez vou mesmo.[VAR 0114(0006)]',
37:'Alola![VAR 0114(0006)]',
},preserved=(12,13,17,18,22,23,37))
put(334,{0:'La-liooonaaaa!!!',2:'Mahina-peeeaaa!!!'},preserved=(0,2))
put(335,{
0:r'Céus, como odeio este lugar...\nÉ cansativo subir tudo isso.[VAR 0114(000A)]',
1:r'Pelo menos você me deu um bom espetáculo.\c\nAcho que valeu a pena vir até aqui.\nE o professor também pediu...[VAR 0114(000A)]',
2:r'Olha, depois de concluir todas as provas\ndas ilhas e as grandes provas,\r\nainda falta uma última coisa...\c\nA prova final.[VAR 0114(000A)]',
3:r'É basicamente uma cerimonia, sabe?\nVocê vence os quatro kahunas em sequência.\r\nMas este ano as coisas mudaram um pouco.\c\nAgora vamos ter uma Liga Pokémon\nde verdade aqui em Alola também.[VAR 0114(000A)]',
4:r'Entao, garoto.\c\nEspero que se dê ao trabalho de ir\nao sopé do Monte Lanakila, em Ula’ula.\c\nLembra da Vila Tapu, nao é?\nOnde estavam fazendo as obras?\c\nEle estará pronto, esperando você lá.[VAR 0114(000A)]',
5:r'Entao, garota.\c\nEspero que se dê ao trabalho de ir\nao sopé do Monte Lanakila, em Ula’ula.\c\nLembra da Vila Tapu, nao é?\nOnde estavam fazendo as obras?\c\nEle estará pronto, esperando você lá.[VAR 0114(000A)]',
6:r'Acho que posso levar você comigo...\nQuer ir? Agora, comigo?[VAR 0114(000A)]',
7:'Entao parece que vamos viajar juntos.[VAR 0114(000A)]',
8:r'Poucas criancas chegam à prova final,\nmas algumas conseguem todo ano.\c\nNessa você nao pode pegar leve.\nSao batalhas de verdade. Com tudo que tem.[VAR 0114(000A)]',
})
