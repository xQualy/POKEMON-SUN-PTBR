from story_batch import put
from text_codec import make_branch
from workbench import read,write,bank_path
texts={
0:r'[VAR TRNAME(0000)].\nObrigada mais uma vez por vir.[VAR 0114(0029)]',
1:'Estava esperando por você...[VAR TRNAME(0000)].[VAR 0114(001F)]',
2:r'Mais uma vez, já reunimos as informacoes\nsobre a Ultracriatura que procuramos.\c\nO senhor Nanu nos contou tudo\no que precisávamos saber.[VAR 0114(0029)]',
3:r'A Ultracriatura avistada nesta ilha\né conhecida pelo codinome Blade...\c\nÉ uma criatura terrível, aparentemente capaz\nde cortar qualquer coisa...\c\nE nao houve apenas um avistamento...[VAR 0114(001F)]',
4:r'A Ultracriatura avistada nesta ilha\né conhecida pelo codinome Blaster...\c\nÉ uma criatura terrível que parece\npossuir uma energia assustadora, capaz\r\nde queimar qualquer coisa...\c\nE nao houve apenas um avistamento...[VAR 0114(001F)]',
5:'Nao podemos perder tempo.[VAR 0114(0029)]',
6:'Vou proteger as áreas habitadas, como sempre.[VAR 0114(0029)]',
7:'[VAR TRNAME(0000)] irá ao local.[VAR 0114(0029)]',
8:r'Senhor Looker, fique de prontidao.\nPedimos que cuide do apoio.[VAR 0114(0029)]',
9:'Ngh![VAR 0114(0029)]',
10:r'A senhora está bem, chefe?\nAcho que está se esforcando demais...[VAR 0114(001F)]',
11:r'Se concordar, ficarei feliz em\nir a campo desta vez e...[VAR 0114(001F)]',
12:r'Estou bem!\nAinda dou conta disso!\c\nAfinal, tenho você para me dar cobertura, nao é?[VAR 0114(0029)]',
13:'...Sim, senhora.[VAR 0114(001F)]',
14:r'Entao vou agora.\n[VAR TRNAME(0000)], desejo boa sorte em batalha![VAR 0114(0029)]',
15:r'Nao se esforce demais, chefe.\nPor favor...tome cuidado.[VAR 0114(001F)]',
16:r'[VAR TRNAME(0000)], isto é para você.\nSuas Pokébolas chamadas Bolas Criatura\r\npara esta missao![VAR 0114(001F)]',
19:r'Devemos descobrir tudo sobre Kartana,\ntambém conhecido como UB Blade.[VAR 0114(0029)]',
20:r'Devemos descobrir tudo sobre Celesteela,\ntambém conhecido como UB Blaster.[VAR 0114(0029)]',
21:r'E...também recebemos notícias da central.\c\nSó resta uma Ultracriatura para cuidarmos.[VAR 0114(0029)]',
22:r'E tivemos bastante trabalho com tantos\nindivíduos dessa última Ultracriatura...\c\nFoi uma situacao bem perigosa.\nMas a senhora ficou bem, chefe?[VAR 0114(001F)]',
23:r'Sim, é claro!\nEu e meus Pokémon ficamos bem!\c\nÉ claro que enfrentamos situacoes difíceis...\nFicar cercada e ser atacada pelos flancos\r\npelas Ultracriaturas foi bem arriscado por um tempo...[VAR 0114(0029)]',
24:'Como eu temia...[VAR 0114(001F)]',
25:r'O que foi, senhor Looker?\c\nVocê anda meio estranho\njá faz algum tempo, nao é?[VAR 0114(0029)]',
26:'Ah...Nao...Nao é nada.[VAR 0114(001F)]',
27:r'Será que...\c\nSerá que é por causa do nosso banquete tao adiado?[VAR 0114(0029)]',
28:r'Ah...\c\nSim! Exatamente! Que desastre,\na senhora descobriu!\c\nA verdade é que estou faminto, morrendo de fome!\nAgora sei bem como um Snorlax se sente![VAR 0114(001F)]',
29:r'Hehe...Você nao tem jeito, senhor Looker.\c\nMas já adiamos isso por bastante tempo.\nVocê deve estar mesmo com fome.\c\nEntao deixe comigo desta vez. Vou encontrar\num restaurante delicioso para nós. ♪[VAR 0114(0029)]',
30:'Ah...Sim, senhora! Obrigado, senhora![VAR 0114(001F)]',
31:r'Fico um pouco sem graca de admitir, mas\neu também estou faminta!\c\nEntao fiquem aqui descansando\nenquanto procuro um lugar para comermos![VAR 0114(0029)]',
32:r'A chefe nao aguenta muito mais...\nEla deve estar exausta.\c\nEla age de um jeito especialmente alegre quando\npassa mal, para esconder sua fraqueza dos outros.[VAR 0114(001F)]',
33:r'Sei que talvez seja um pouco tarde...\nMas há algo que gostaria de contar.[VAR 0114(001F)]',
34:r'É algo que aconteceu\nhá cerca de 10 anos...\c\nVim a Alola naquela época com uma equipe\nde três pessoas para eliminar uma Ultracriatura...[VAR 0114(001F)]',
35:r'É claro que nao usávamos esse nome na época.\nEra apenas uma criatura perigosa.\c\nNossa equipe conseguiu encurralar a criatura.\nE entao tentamos acabar com ela...[VAR 0114(001F)]',
36:'Mas alguém fez besteira.[VAR 0114(0030)]',
37:'Nanu...[VAR 0114(001F)]',
38:r'Este tolo hesitante aqui sentiu pena\ndo monstro, mesmo que só por um instante.\c\nFoi o bastante para a Ultracriatura matar\na terceira integrante da nossa equipe.[VAR 0114(000A)]',
39:r'Nao posso negar...\nCometi um erro de julgamento.\c\nNao levei em conta que ela\nnao tinha treinamento de combate...[VAR 0114(001F)]',
40:'Ela era só uma isca para a Ultracriatura...[VAR 0114(000A)]',
41:r'E a Polícia Internacional sabia...\c\nAs Ultracriaturas procuram sem descanso\nquem atravessou uma Ultrafenda.\c\nA passagem deve mudar a pessoa de algum modo...\ncomo se tivesse sido banhada por uma energia...\r\nAlgo que as criaturas conseguem farejar ou sentir...\c\nAcredita-se que as Ultracriaturas consigam\nrastrear essas pessoas como se seguissem um cheiro.[VAR 0114(001F)]',
42:r'Os monstros nao vêm para cá por escolha.\nNao querem estar aqui.\c\nEntao sentem aquele cheiro conhecido\ne acham que haverá uma fenda. Que vao voltar para casa.[VAR 0114(000A)]',
43:r'Nanu, você a chamou de isca...\nEla era mesmo, nao era?[VAR 0114(001F)]',
44:'Desgarrado...[VAR 0114(000A)]',
45:r'É como a Polícia Internacional os chama.\nHumanos que surgem de uma Ultrafenda...\c\ne aqueles que recebem uma grande quantidade\nda energia que escapa delas.\c\nEla tinha atravessado uma fenda.\nVeio de outro mundo.\c\nE foi colocada na nossa equipe\npara ajudar a atrair a Ultracriatura...[VAR 0114(001F)]',
46:r'E agora você está repetindo a história.\c\nTem um Desgarrado aqui mesmo, nao tem?\nIsso mesmo, garoto. Estou falando de você.[VAR 0114(000A)]',
47:r'E agora você está repetindo a história.\c\nTem uma Desgarrada aqui mesmo, nao tem?\nIsso mesmo, garota. Estou falando de você.[VAR 0114(000A)]',
48:r'Sim...\nÉ verdade. '+make_branch('GENDBR',0xFF,'Ele','Ela')+r' atravessou uma Ultrafenda.\c\n[VAR TRNAME(0000)] recebeu essa energia,\nentao pode mesmo ser '+make_branch('GENDBR',0xFF,'um Desgarrado','uma Desgarrada')+r'.\c\nMas...[VAR 0114(001F)]',
49:'Voltei...[VAR 0114(0029)]',
50:r'Desculpe, jovem [VAR TRNAME(0000)].\nVamos continuar essa conversa outra hora.[VAR 0114(001F)]',
51:r'Desculpem, vocês dois...\nNao consegui uma reserva no restaurante...\c\nParece que é um lugar muito popular...[VAR 0114(0029)]',
52:'Ei, mocinha.[VAR 0114(000A)]',
53:r'Senhor Nanu...\nNao sabia que estava aqui.[VAR 0114(0029)]',
54:r'Outro daqueles monstros apareceu.\nDesta vez, na Ilha Poni.\c\nConto mais quando chegarem lá. Encontramos\nno restaurante flutuante da Vila do Povo do Mar.[VAR 0114(000A)]',
55:r'O próximo parece um adversário bem difícil.\nPreparem-se direito.[VAR 0114(000A)]',
56:r'A-ah...Sim, é claro que vamos.\nObrigada de novo, senhor Nanu.[VAR 0114(0029)]',
57:'... ... ...[VAR 0114(001F)]',
58:r'Humm...senhor Looker?\nEstá tudo bem?[VAR 0114(0029)]',
59:r'É claro...Tudo bem...\nSem problema algum...[VAR 0114(001F)]',
60:r'Entao vou para o restaurante flutuante\nna Ilha Poni.\c\nQuando puder, [VAR TRNAME(0000)],\nvenha se juntar a nós.[VAR 0114(0029)]',
61:r'Entao agora vamos para Poni...\nConto com você, [VAR TRNAME(0000)].\c\nNos encontraremos no restaurante flutuante\nda Vila do Povo do Mar...[VAR 0114(001F)]',
}
bank=read(bank_path('story_text',430))
for dest,srcbank,srcid in [(17,429,21),(18,428,48)]:
    r=read(bank_path('story_text',srcbank))['records'][srcid]
    assert r['source']==bank['records'][dest]['source']
    texts[dest]=r['target']
put(430,texts,preserved=(9,57))
p=bank_path('story_text',430)
b=read(p)
b['records'][9]['reason']='Interjeicao de mal-estar mantida em contexto.'
b['records'][57]['reason']='Pausa silenciosa intencional no dialogo.'
write(p,b)
