"""Story continuation: Ultra Wormholes, rescue aftermath, and arrival on Poni."""
from story_batch import put
from text_codec import make_branch
from workbench import read, bank_path, apply

# Same complete Hala scene in the second version-specific bank; retain both IDs.
scene = read(bank_path('story_text',275))['records']
other = read(bank_path('story_text',276))['records']
assert [(r['id'],r['source']) for r in scene] == [(r['id'],r['source']) for r in other]
put(276,{r['id']:r['target'] for r in scene},preserved=(4,))

put(278,{
0:'Depressa. Por aqui.[VAR 0114(0014)]',
1:'Q-que lugar é este...?[VAR 0114(0006)]',
2:r'O que acha?\nÉ minha colecao particular.\c\nMeus preciosos bebês...\c\nTodos serao preservados aqui pela eternidade.[VAR 0114(0014)]',
3:r'Mas minha pobre criatura...\c\nQue confusao, que fúria deve sentir\nao chegar a este mundo estranho?\c\nNao seria certo prender seus sentimentos\nnuma caixa pequena como estas...\c\nEla precisará se expressar.\c\nAcho que vou deixá-la descarregar toda\nsua fúria sobre Alola como quiser![VAR 0114(0014)]',
4:'Ei! [VAR TRNAME(0000)]![VAR 0114(0007)]',
5:'Uau! E a Lílian![VAR 0114(0007)]',
6:'Que bom ver que você tá bem![VAR 0114(0007)]',
7:r'Ah, querido Hau.\nVocê veio também?[VAR 0114(0014)]',
8:r'Humpf. E Gladio.\nPrecisa ser tao desleixado?[VAR 0114(0014)]',
9:r'Vai me ouvir, pelo menos?\c\nNao abra a Ultrafenda.\nNao pode deixar as criaturas à solta![VAR 0114(0013)]',
10:r'A filha que roubou meu Cosmog\ne o filho que levou meu Type: Null!\c\nSó fiz dar a vocês dois todo o meu amor,\ne vocês só fizeram me trair!\r\nNao têm direito de pedir minha atencao agora![VAR 0114(0014)]',
11:r'O quê?\nFilha? Filho?[VAR 0114(0007)]',
12:r'Espera!\c\nVocês sao uma família?![VAR 0114(0007)]',
13:r'Talvez já tenhamos sido, querido Hau.\nMas esses ingratos ao seu lado me abandonaram.[VAR 0114(0014)]',
14:r'Mas isso nao importa agora.\nNada disso importa agora![VAR 0114(0014)]',
15:r'Consegui abrir a Ultrafenda usando apenas\nos gases extraídos de Cosmog quando\r\nestava no Paraíso Aether, nao consegui?[VAR 0114(0014)]',
16:r'Mas agora tenho o próprio Cosmog\naqui dentro desta caixa...\c\nSe usar o corpo inteiro dele,\nquantas Ultrafendas poderei abrir?\c\nQuantas doces criaturas virao até mim?[VAR 0114(0014)]',
17:r'Por favor...\nPare...\c\nSe Nebby nao...\nSe fizer ele gastar muito do seu poder...\r\nVocê nao entende o que vai acontecer![VAR 0114(0006)]',
18:r'Quando fugimos do Paraíso Aether...\nEle ficou um tempao sem conseguir se mexer...[VAR 0114(0006)]',
19:'Se usar poder demais, ele vai morrer![VAR 0114(0006)]',
20:r'Vejam...\c\nAbrirei a Ultrafenda para vocês...\nVenha a mim, minha doce criatura![VAR 0114(0014)]',
})
put(279,{
0:'Estao vendo?![VAR 0114(0014)]',1:'Por toda Alola![VAR 0114(0014)]',
2:'P...ew...',
3:r'Ah... Precisa fazer barulho até ai dentro?\nQue Pokémon irritante.\c\nSó preciso do seu poder![VAR 0114(0014)]',
4:r'Mas tenho que admitir...\nParece que esse poder me serviu muito bem.[VAR 0114(0014)]',
5:r'Devem estar surgindo muitas criaturas\nbelíssimas por toda Alola neste instante![VAR 0114(0014)]',
6:r'Olhem!\nEm Akala e Poni...\c\nAté na Ilha Melemele![VAR 0114(0014)]',
7:'Ho ho ho ho![VAR 0114(0014)]',
8:'Perto da Trilha Mahalo, na Ilha Melemele...',
},preserved=(2,7))
for bank in (280,281,286):
    row=read(bank_path('story_text',bank))['records'][0]
    assert row['source']=='n/a'
    if row['status']=='pending':
        apply('story_text',bank,[{'id':0,'source':'n/a','target':'n/a','status':'preserved',
            'reason':'Marcador n/a isolado em banco de uma entrada; indica conteudo nao aplicavel, sem fala a localizar.'}])

put(282,{
0:'Jrrr-rrr-rrr...',
1:'He he! Minha doce criatura.[VAR 0114(0014)]',
2:r'Senhora presidente...\nO experimento deu certo, hein?\c\nHora de capturar essa Ultracriatura sinistra\ne esmagar esses abusados irritantes![VAR 0114(0017)]',
3:'Tem razao...[VAR 0114(0014)]',
4:r'Guzma.\c\nCale essas criancas para mim.\c\nNao quero ouvi-las novamente.[VAR 0114(0014)]',
5:'Vou deter a criatura![VAR 0114(0013)]',
6:'Meu parceiro Null nasceu para matar criaturas![VAR 0114(0013)]',
7:'Hau, cuide do Guzma![VAR 0114(0013)]',
8:r'[VAR TRNAME(0000)]!\nImpeca a presidente!!!\c\nSenao, Alola será tomada por criaturas![VAR 0114(0013)]',
9:r'[VAR TRNAME(0000)]!\nPrecisamos recuperar Nebby![VAR 0114(0006)]',
10:r'Que decepcao...\nPensar que todos vocês sao tao limitados...[VAR 0114(0014)]',
11:r'Vao assustar minha doce criatura!\c\n[VAR TRNAME(0000)]...\nParece que preciso silenciar você primeiro.[VAR 0114(0014)]',
},preserved=(0,))
put(283,{
0:'Humpf...[VAR 0114(0014)]',
1:r'Só quero minha preciosa criatura!\nNao me importo com nenhum de vocês![VAR 0114(0014)]',
2:r'Nao!\nA Ultrafenda está desaparecendo...[VAR 0114(0014)]',
3:'Guzma. Venha comigo.[VAR 0114(0014)]',4:'Sim, senhora...[VAR 0114(0017)]',
5:r'Vamos capturar a criatura com\na Bola Criatura que desenvolvemos aqui.[VAR 0114(0014)]',
6:'Mae![VAR 0114(0006)]',7:'Por quê?![VAR 0114(0006)]',
8:r'Nebby...\nVocê está... bem?[VAR 0114(0006)]',
9:'N-Nebby...[VAR 0114(0006)]',10:'O que foi?[VAR 0114(0013)]',
11:r'Ele mudou de forma...\nE nao se mexe...[VAR 0114(0006)]',
12:r'Vamos sair daqui.\nNada de bom pode acontecer aqui.[VAR 0114(0013)]',
})
put(284,{
0:r'Vocês estao todos bem...\nAh, gracas aos céus...[VAR 0114(0016)]',
1:r'É, talvez.\c\nMas ainda temos muito a fazer...[VAR 0114(0013)]',
2:r'A presidente e Guzma\ndesapareceram na Ultrafenda...[VAR 0114(0013)]',
3:r'E ainda tem Cosmog. Precisamos saber\npor que ele parou de se mexer assim...[VAR 0114(0013)]',
4:r'Mesmo sendo... desse jeito,\nSamina ainda é nossa mae.\c\nNao podemos deixá-la no mundo da criatura.[VAR 0114(0013)]',
5:r'Talvez possamos ir a outros mundos se tivermos\no Pokémon Lendário de Alola ao nosso lado.\c\nO povo de Alola o venera,\nmas nem sei se ele existe...[VAR 0114(0013)]',
6:r'É claro que existe!\nAfinal, as criaturas existem.\c\nTenho certeza de que podemos achá-lo.\nVamos encontrar o Pokémon Lendário![VAR 0114(0007)]',
7:'Tudo vai ficar bem',8:'Você tem razao',
9:r'Preciso agradecer aos dois...\nA você, [VAR TRNAME(0000)], e a você, Hau...[VAR 0114(0006)]',
10:'Mas... agora é minha vez de fazer algo.[VAR 0114(0006)]',
11:r'Peguei Nebby e fugi com ele,\nmas fugir nao mudou nada...\c\nDesta vez, preciso me impor\ne enfrentar minha mae de frente![VAR 0114(0006)]',
12:r'Vou dar tudo de mim!\nVou encontrar meu próprio Poder Z![VAR 0114(0006)]',
13:'Lílian, você é incrível...[VAR 0114(0007)]',
14:r'Senhorita Lílian...\c\nSe você e seus amigos quiserem descansar\nprimeiro, preparei algumas camas\r\nnos alojamentos dos funcionários...[VAR 0114(0016)]',
15:'Vamos aceitar.[VAR 0114(0013)]',16:'É, tô acabado![VAR 0114(0007)]',
17:r'Acho... que vou dormir aqui.\c\nNa cama que eu dividia com minha mae\nquando era pequena...\c\nSó mais uma vez...[VAR 0114(0006)]',
})
put(285,{
0:r'[VAR TRNAME(0000)]?\c\nA senhorita Lílian espera lá fora...\nSe já puder ir encontrá-la.[VAR 0114(0016)]',
})
put(287,{
0:r'Comprei estas roupas em Malie...\nAcha que combinam comigo?[VAR 0114(0006)]',
1:'Com certeza',2:'Nao sei...',
3:r'Ah, [VAR TRNAME(0000)]...\nObrigada![VAR 0114(0006)]',
4:r'Ah, [VAR TRNAME(0000)]!\nEstou me esforcando de verdade, sabia?[VAR 0114(0006)]',
5:r'Sinto que tenho tanta coisa para fazer agora...\nPara salvar Nebby...\r\nPara salvar minha mae...[VAR 0114(0006)]',
6:r'Eu... quero ser como você, [VAR TRNAME(0000)].\c\nQuero ser forte para enfrentar qualquer prova.[VAR 0114(0006)]',
7:r'Por isso vou me esforcar ao máximo!\c\nEsta é minha forma com Poder Z![VAR 0114(0006)]',
8:'Entao era aqui que vocês estavam.[VAR 0114(0013)]',
9:'Achei isto lá embaixo.[VAR 0114(0013)]',
10:r'É a Flauta do Sol.\c\nParece ser um artefato do passado de Alola.\c\nDizem que deve ser tocada\nsob a luz do sol.[VAR 0114(0013)]',
11:r'É a Flauta da Lua.\c\nParece ser um artefato do passado de Alola.\c\nDizem que deve ser tocada\nsob a luz da lua.[VAR 0114(0013)]',
12:r'A Flauta do Sol e a Flauta da Lua.\nDizem que, tocadas juntas, elas podem\r\nchamar o Pokémon Lendário...\c\nIsso se você acreditar em mitos antigos.[VAR 0114(0013)]',
13:r'Parece que aquela mulher planejava\naté colocar o Pokémon Lendário\r\nna colecaozinha dela.[VAR 0114(0013)]',
14:'Tome. Leve isto.[VAR 0114(0013)]',
15:r'É uma Bola Mestra.\nCaptura qualquer Pokémon sem falhar.[VAR 0114(0013)]',
16:r'Conto com você para ajudar Lílian.\nÉ o mínimo que posso fazer.[VAR 0114(0013)]',
17:'Mas... o que você vai fazer, Gladio?[VAR 0114(0006)]',
18:r'Resolver essa confusao.\nPreciso por o Paraíso Aether em ordem.[VAR 0114(0013)]',
19:r'Eu queria ir para o mais longe possível\ndaqui, junto com Null...\c\nMas, no fim, parece que acabei\nde volta ao mesmo lugar...[VAR 0114(0013)]',
})
put(288,{
0:'[VAR TRNAME(0000)]![VAR 0114(0007)]',
1:r'Ei, é a Lílian... nao é?!\c\nO que aconteceu com você?![VAR 0114(0007)]',
2:r'Sim, sou eu!\nAgora também estou pronta para dar tudo de mim![VAR 0114(0006)]',
3:'Você tá... fantástica![VAR 0114(0007)]',
4:'O que disse?[VAR 0114(0013)]',
5:r'Vou treinar ainda mais!\nPreciso fazer mais![VAR 0114(0007)]',
6:r'Vivo sendo salvo por [VAR TRNAME(0000)]\ne pelos Pokémon d'+make_branch('GENDBR',0x0000,'ele','ela')+', né?[VAR 0114(0007)]',
7:r'Isso nao basta.\nPreciso conseguir salvar Pokémon sozinho!\c\nSenao, nunca vou ser kahuna de uma ilha.\nNunca vou fazer as pessoas sorrirem de verdade![VAR 0114(0007)]',
8:r'E ainda nem fiz a prova da Acerola.\nTenho muito que correr atrás.[VAR 0114(0007)]',
9:'Desculpem por envolver vocês nos nossos problemas de família.[VAR 0114(0013)]',
10:r'É...\c\nMas vimos coisas que quase ninguém\nteria a chance de ver!\c\nQuem sabe, treinando mais, eu consiga\nver outras coisas incríveis assim![VAR 0114(0007)]',
11:r'É. Nossa mae gosta de fazer as coisas\nde um jeito... extravagante.[VAR 0114(0013)]',
12:'Fiquei muito feliz que você também veio, Hau.[VAR 0114(0006)]',
13:r'Pelo menos posso levar vocês à próxima ilha.\nA Ilha Poni.\c\nEspero vocês no cais.[VAR 0114(0013)]',
14:r'Vamos, [VAR TRNAME(0000)]!\nVamos mostrar ao mundo do que somos capazes![VAR 0114(0006)]',
15:r'Acho que é hora de desejar boa viagem, né?\c\nVou treinar muito minha equipe e eu mesmo\naté a gente se ver de novo, [VAR TRNAME(0000)].\c\nPrepare-se pra surpresa da sua vida![VAR 0114(0007)]',
},preserved=(0,))
put(289,{
0:'Tudo pronto para ir?[VAR 0114(0013)]',1:'Certo.[VAR 0114(0013)]',
2:'Entao vou esperar aqui.[VAR 0114(0013)]',
3:r'Vamos, [VAR TRNAME(0000)]!\nCom tudo que temos![VAR 0114(0006)]',
})
put(290,{
0:r'Ilha Poni...\c\nQuase ninguém mora aqui, mas há muita\nnatureza para explorar.[VAR 0114(0013)]',
1:'Vao. Encontrem o kahuna.[VAR 0114(0013)]',
2:r'O kahuna da Ilha Poni também protege\no santuário onde o povo de Alola\r\nvenera o Pokémon Lendário.\c\nTalvez saiba de algo\nque possa ajudar vocês.[VAR 0114(0013)]',
3:r'Gladio...\c\nObrigada por isso.[VAR 0114(0006)]',
4:r'Mas... quando você pegou Null e saiu\ndo Paraíso Aether, há dois anos...\r\nMe deixou sozinha com a mamae!\r\nEla ficou tao ruim depois que você foi!\c\nSe eu nao tivesse Lara comigo...[VAR 0114(0006)]',
5:r'Desculpe...\c\nNao estive ao seu lado quando precisou de mim.\c\nNa época, eu só conseguia pensar\nem como salvar Null...\c\nEra essa a batalha que eu travava.\c\nMas agora você encontrou sua própria batalha.\nSei que consegue enfrentá-la.[VAR 0114(0013)]',
6:r'[VAR TRNAME(0000)].\nEstou bem. Nao precisa se preocupar.\r\nAgora sei o que preciso fazer.[VAR 0114(0006)]',
7:r'E...\c\nNao sei. Talvez pareca estranho, mas...\c\nEstou até animada.[VAR 0114(0006)]',
8:r'Ilha Poni, lá vamos nós! Bzzt-zzt!\c\nQue novos Pokémon vamos conhecer\nde bracos abertos aqui, [VAR TRNAME(0000)]?\r\nSe eu tivesse bracos! Bzzzzzzt![VAR 0114(0035)]',
})
