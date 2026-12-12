"""Manually authored continuation of early story; preserves completed records."""
from workbench import apply, read, bank_path
from text_codec import make_branch

def put(bank,texts,preserved=()):
    b=read(bank_path('story_text',bank))
    updates=[]
    for ident,target in texts.items():
        if b['records'][ident]['status']!='pending': continue
        row={'id':ident,'target':target}
        if ident in preserved:
            row.update(status='preserved',reason='Nome próprio, vocalização Pokémon ou conteúdo técnico preservado após leitura em contexto.')
        updates.append(row)
    apply('story_text',bank,updates)

put(61,{
0:r'E aí, [VAR TRNAME(0000)]!\nValeu por trazer '+make_branch('GENDBR',0,'ele','ela')+r', Lílian![VAR 0114(0005)]',
1:r'Claro. Estou aqui para ajudar...\nAfinal, sou sua assistente, não é?[VAR 0114(0006)]',
2:r'Os golpes do Rockruff estavam tão estilosos\nque minha pesquisa estava indo muito bem.\c\nEi, [VAR TRNAME(0000)], me empresta sua Pokédex\npor um segundo?[VAR 0114(0005)]',
3:r'E aí, o que achou do lugar?\nNada mal, né?[VAR 0114(0005)]',
4:r'Mas não foi pra isso que te chamei.\nOlha! Finalmente chegou![VAR 0114(0005)]',5:'“Chegou”...?[VAR 0114(0006)]',
6:r'O que foi, Lílian? Não me deixe\nfalar sozinho![VAR 0114(0005)]',
7:r'Tem um Pokémon chamado Rotom\ndentro da sua Pokédex...[VAR 0114(0005)]',8:'Sério?',9:'Rotom?',
10:r'Ah, posso falar sobre Rotom.\c\nÉ um Pokémon peculiar, cujo corpo é feito\nde algo parecido com eletricidade.\r\nEle consegue morar dentro de máquinas.[VAR 0114(0006)]',
11:r'Isso aí, parceiro! E pra aproveitar\nessa habilidade incrível do Rotom...',
12:r'Esta é a nova geração de Pokédex,\nmas ela só fica completa quando o Rotom entra\r\nneste corpo feito especialmente pra ele!',
13:r'Um jeito totalmente novo de pessoas\ne Pokémon se comunicarem. Uhu!\c\nE, por enquanto, só existem umas poucas\ndessas belezinhas no mundo!',
14:r'Agora, se eu melhorar sua Pokédex\ncom as peças que acabaram de chegar...[VAR 0114(0005)]',15:'Kzzzt!',
16:r'Opa! Foi mal, Rotom.\nTe peguei de surpresa?[VAR 0114(0005)]',17:'Zzzt?',
18:r'Rotom!\c\nVem cá! Melhorei sua Pokédex favorita!\c\nDá uma Mãozinha pra\n[VAR TRNAME(0000)], tá?[VAR 0114(0005)]',19:'Kzzzttt!!',
20:r'Viu, [VAR TRNAME(0000)]?\nAgora o Rotom pode falar com você!\c\nPelo que tô vendo, parece que\nele foi com a sua cara![VAR 0114(0005)]',
22:'E como, exatamente, isso vai ajudar?[VAR 0114(0006)]',
23:r'[VAR TRNAME(0000)] ainda está em Alola\nhá pouco tempo.\c\nEntão dei esta Rotom Dex especial pra '+make_branch('GENDBR',0,'ele','ela')+r'\npra ajudar '+make_branch('GENDBR',0,'ele','ela')+r' a se orientar.[VAR 0114(0005)]',
24:'Agradeço muito',25:'Prazer, Rotom!',26:r'Basta olhar pro Rotom pra ver aonde\nvocê está indo. E, com um toquinho nele,\r\ndá até pra consultar o [VAR COLOR(0001)]Mapa da Região[VAR COLOR(0000)]![VAR 0114(0005)]',
27:'A-lo-la![VAR 0114(0007)]',
28:r'A brisa do mar cantou para mim\ne me trouxe até vocês![VAR 0114(0007)]',29:'Uau-au-au![VAR 0114(0007)]',
30:'Aquilo é um sótão?! Que demais![VAR 0114(0007)]',
31:r'Não! É um espaço particular!\c\nO professor teve a gentileza de me deixar\nficar lá...[VAR 0114(0006)]',
32:r'Se você vê uma pessoa ou um Pokémon\nprecisando de ajuda, é só ajudar...\r\nCerto, [VAR TRNAME(0000)]? Hau?[VAR 0114(0005)]',
33:r'É por isso que estou deixando a Lílian\nficar no sótão.[VAR 0114(0005)]',
},preserved=(15,17,19))
put(62,{
7:r'Então, [VAR TRNAME(0000)], deixo esta Rotom Dex\nnas suas mãos!\c\nRotom, cuida bem de [VAR TRNAME(0000)], tá?[VAR 0114(0005)]',
8:r'Então essa é a Rotom Dex?\nEla é até bonitinha.[VAR 0114(0007)]',
9:r'Certo, você precisa saber umas coisas\nimportantes sobre o [VAR COLOR(0001)]desafio das ilhas[VAR COLOR(0000)].[VAR 0114(0005)]',
10:r'O desafio das ilhas é sua chance de se tornar\no Treinador mais forte... o [VAR COLOR(0001)]campeão[VAR COLOR(0000)]\r\n[VAR COLOR(0001)]do desafio das ilhas[VAR COLOR(0000)]. Uhu!\c\nÉ uma grande aventura pra você e seus\nPokémon viverem juntos![VAR 0114(0005)]',
11:r'Alola é formada por quatro ilhas principais,\ne cada uma tem seu próprio kahuna.\c\nDizem que, para conquistar o reconhecimento\ndos kahunas, é preciso superar [VAR COLOR(0001)]sete provas[VAR COLOR(0000)].[VAR 0114(0006)]',
12:r'[VAR TRNAME(0000)]!\c\nQuero que você e [VAR PKNAME(0001)] saiam por aí\ne tentem!\c\nVocê soube aproveitar os golpes do seu\nPokémon já na primeira batalha.\c\nAcho que tem talento pra despertar\na força dos Pokémon, viu?[VAR 0114(0005)]',
13:'Então, eu topo!',14:'Hum... não tenho certeza...',15:r'Vamos!\nVocê tem que tentar![VAR 0114(0007)]',
16:r'Você acabou de chegar a Alola, né? Deve ser\ndifícil se identificar com nossos costumes.[VAR 0114(0005)]',
17:r'Mas eu dediquei minha vida a estudar os golpes\ndos Pokémon, e quero muito ver você\c\nconhecendo Pokémon de todo tipo\nno desafio das ilhas.\c\nVai lá e tenta, parceiro![VAR 0114(0005)]',
18:r'Isso aí! Eu dediquei minha vida a estudar\nos golpes dos Pokémon e quero muito ver você\c\nconhecendo Pokémon de todo tipo\nno desafio das ilhas![VAR 0114(0005)]',
19:r'Aqui! Todo mundo que participa ganha\num destes amuletos do desafio das ilhas.[VAR 0114(0005)]',
20:'Eu também ganhei um do meu avô![VAR 0114(0007)]',
21:r'Então tá, [VAR TRNAME(0000)]! Você também, Hau!\nVamos nessa![VAR 0114(0005)]',22:'Tá bom!',23:'O quê?',
24:'Pra Escola de Treinadores![VAR 0114(0005)]',
25:r'Vocês precisam aprender o básico\nda vida de Treinador batalhando.\c\nO caminho até ser campeão do desafio\ndas ilhas é longo, e a Escola de Treinadores\r\né o primeiro passo![VAR 0114(0005)]',
26:'E você, Hau?[VAR 0114(0005)]',
27:r'Eu tô bem. Só quero brincar com meus Pokémon!\nQuer dizer, treinar com eles. Isso![VAR 0114(0007)]',
28:r'O desafio das ilhas...\c\nEntão é assim que o povo de Alola se conecta\ncom o mundo ao seu redor.[VAR 0114(0006)]',
29:r'E como você se aproximou tão rápido\nde [VAR PKNAME(0001)] e de Rotom, mesmo\r\nacabando de conhecê-los...\c\nAté Nebulino gosta de você! Acho que tem\nalgo em você que faz os Pokémon ficarem\r\nà vontade ao seu lado.[VAR 0114(0006)]',
30:r'Lílian!\nCuida de [VAR TRNAME(0000)], tá?\c\nAté '+make_branch('GENDBR',0xFF,'ele','ela')+r' se acostumar ao Rotom, ajude-'+make_branch('GENDBR',0xFF,'o','a')+r' a encontrar\n'+make_branch('GENDBR',0xFF,'seu','seu')+r' caminho![VAR 0114(0005)]',
})
put(63,{0:r'Espere um pouco.\nDeixe eu mostrar o Centro Pokémon primeiro.[VAR 0114(0006)]'})
put(64,{
0:r'Se falar com a mulher no balcão, ela pode\ndeixar seus Pokémon com a saúde perfeita.[VAR 0114(0006)]',
1:r'É incrível, não é?\c\nNão suporto ver Pokémon sofrendo...[VAR 0114(0006)]',
2:r'Você também pode guardar Pokémon no PC\naqui ou retirá-los.[VAR 0114(0006)]',
3:r'E no Poké Mart há todo tipo de item\nque pode ajudar você nas provas.\c\nNo seu lugar, eu daria uma olhada.[VAR 0114(0006)]',
4:'Ali fica o café.[VAR 0114(0006)]',
5:r'Às vezes, gosto de relaxar ali tomando\num copo gelado de Leite Moomoo.[VAR 0114(0006)]',
6:r'Li uma coisa num guia de viagem\nsobre Alola...\c\nParece que cada Centro Pokémon daqui\ntem uma seleção diferente de bebidas.\r\nComo será que escolhem o que servir?[VAR 0114(0006)]',
7:r'Os cafés também podem oferecer mais que bebidas.\c\nOuvi dizer que vendem guloseimas especiais\ne que os funcionários às vezes dão dicas para as provas.[VAR 0114(0006)]',
8:'Pew!',
9:r'Agora devemos ir à Escola de Treinadores.\c\nMas cuide dos seus Pokémon primeiro\nse achar que eles precisam de uma ajudinha.[VAR 0114(0006)]',
},preserved=(8,))
put(65,{
0:r'Chegamos.\nVeja, a Escola de Treinadores fica...[VAR 0114(0006)]',
1:r'É um... um...\nMas o que é isso?![VAR 0114(0006)]',
2:r'Bem, parece que não vamos passar por ali\ntão cedo, por causa daquele Tauros...[VAR 0114(0006)]',
3:r'Mas só pretendíamos ir até\na Escola de Treinadores mesmo.[VAR 0114(0006)]',
4:r'Vamos deixar que outra pessoa resolva isso.\nVenha comigo.[VAR 0114(0006)]',5:'Moo-aaarrr!',
},preserved=(5,))
