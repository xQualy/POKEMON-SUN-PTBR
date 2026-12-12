from story_batch import put
from text_codec import make_branch
from workbench import read,bank_path
put(433,{
1:'Hum...Hum!',
2:r'Já sei! Olhe só para você!\nParece um Treinador Pokémon de bom senso!',
3:r'Quero pedir uma coisa a um Treinador\npromissor como você!',
4:'O que me diz?',5:'Estou ouvindo',6:'Prefiro nao...',
7:r'Humm...Hummmmm...\nBem, é uma pena...',
8:r'Ah! Ah, obrigado!\nQue gentileza sua!',
9:r'Estou aqui pesquisando\nvários Pokémon.\c\nPreciso registrar as diferencas entre 10\nespécies de Pokémon para minha amostra,\r\nmas trabalhei tanto que minhas costas\r\nestao me matando...',
10:r'Mas entao você apareceu!\c\nParece um jovem Treinador sensato,\njustamente o tipo de pessoa de que preciso!\c\nQuero pedir que capture 10 espécies\ndiferentes de Pokémon para mim.\r\nNao é pedir demais, é?',
11:r'Ah! Mas...Olhe só! Já?!\c\nVocê já capturou mais de 10 espécies\nde Pokémon! Entao me mostre!',
12:r'Ah, sim. Perfeito!\c\nSao todos os dados de que precisava. Obrigado!',
13:r'Tome. Que tal ficar com isto?\nUm pequeno agradecimento pela ajuda.',
14:r'Agradeco muito pela ajuda,\njovem Treinador de bom senso!\c\nMal posso esperar para ver as conquistas\nde alguém tao promissor e cheio de iniciativa!',
15:'Boa sorte por aí!',
16:r'Quero que capture 10 espécies\ndiferentes de Pokémon para mim.\r\nAs que quiser. Basta serem 10 diferentes!',
})
put(434,{
0:r'Leve isto como lembranca do observatório\ne guarde um pedacinho do espaco com você!',
1:r'É um fragmento que caiu na Terra\nquando um cometa passou pelo nosso planeta!\c\nDá para sentir a imensidao do espaco!\nOooh, que sensacao de aventura!',
})
items={r['source']:r['target'] for r in read(bank_path('game_text',36))['records']}
put(435,{
0:r'Você derrotou Olivia, nao foi?\c\nPara comemorar sua vitória, vou dar\num item especial![VAR 0114(001B)]',
1:'O item que acabei de dar é '+items['Reveal Glass']+r'.\c\nÉ um espelho que muda a forma\nde Tornadus, Thundurus e Landorus.[VAR 0114(001B)]',
2:r'Espelhos podem ser assustadores, nao é?\c\nÀs vezes, depois de trabalhar a noite inteira,\nolho no espelho e parece que vejo\r\num estranho me encarando...[VAR 0114(001B)]',
})
put(436,{
0:r'Você aí!\nConhece o Pokémon chamado Genesect?[VAR 0114(002B)]',
1:'Conheco!',2:'Nao conheco',
3:r'Entao só posso admitir que você\ncorresponde a todas as minhas expectativas![VAR 0114(002B)]',
4:'Entao permita que eu explique![VAR 0114(002B)]',
5:r'Genesect é um Pokémon que viveu\nhá 300 milhoes de anos.\c\nDepois, uma organizacao chamada Equipe Plasma\no modificou, colocando um canhao em suas costas.[VAR 0114(002B)]',
6:r'As capacidades do canhao podiam ser ativadas\ncom certos discos criados pelos cientistas\r\ndo Laboratório P2.\c\nAcho que você pode usá-los\ncomo devem ser usados.[VAR 0114(002B)]',
7:r'Só acreditar nos seus Pokémon nao garante\nque conseguirá fazer tudo o que quiser.\c\nMas muitas coisas com certeza darao errado\nse você nao acreditar neles.\c\nSó a confianca entre Treinador e Pokémon\npode superar esses obstáculos![VAR 0114(002B)]',
8:r'Você aí!\nSaiba que existe um centro de batalhas\r\nna Ilha Poni chamado Árvore de Batalha.\c\nEstou ansioso para ver que Treinadores\ne Pokémon encontrarei por lá![VAR 0114(002B)]',
9:r'Você aí!\nSabe que existe um centro de batalhas\r\nna Ilha Poni chamado Árvore de Batalha, nao é?\c\nEstou ansioso para ver que tipo\nde batalhas você terá por lá![VAR 0114(002B)]',
})
texts={
0:r'Qual será o segredo do lago\ndeste jardim?',
1:r'Ah! Escute! Finalmente descobri\no segredo do lago deste jardim!\c\nSe pudesse ver todo o jardim de cima,\no lago pareceria um Pokémon!\c\nQue tal uma perguntinha?\nCom qual Pokémon este lago se parece?',
11:'Nao sei',
12:r'Nao diga só que nao sabe e desista!\nQue tal dar uma volta no lago?',
13:r'Nada disso! Passou longe...\nPor que nao olha o lago com mais atencao?',
14:r'Bingo! É isso!\nUm prêmio para '+make_branch('GENDBR',0xFF,'o garoto','a garota')+r'!\c\nVocê acertou! O lago deste jardim\ntem mesmo o formato de um Gyarados!\r\nE, como recompensa...vou dar algo legal!',
15:r'E assim termina nossa pergunta!\nRápido como um Balao de Ar estoura!\c\nTalvez nao devesse ter dado alternativas.\nFicou fácil demais!',
16:r'Será que quem projetou este jardim\nadorava Gyarados?\r\nTalvez haja um significado bem profundo!',
}
bank=read(bank_path('story_text',437))
for i in range(2,11): texts[i]=bank['records'][i]['source']
put(437,texts,preserved=tuple(range(2,11)))
put(438,{
0:r'Ai! Arghhh!\c\nPoeira nos olhos! Poeira por toda parte!\nAté meus Pokémon estao esfregando os olhos!',
1:r'Entra tanta poeira nos meus olhos\nneste deserto terrível, sabe?\c\nE meus Pokémon também\nvêm esfregando muito os olhos...\c\nComo estao seus Pokémon?\nOs olhos deles aguentam essa bagunca?',
2:'Estao brilhando',3:'Nao param de fungar',4:'Estao meio embacados',
5:r'Bem, parece que eles podem estar\ndormindo pouco. Aqueca-os e deixe descansar.',
6:r'Nao seriam os narizes, em vez dos olhos?\nSe estiver escorrendo pelo rosto,\r\ncuide bem dos seus Pokémon e limpe para eles!',
7:r'Bem, isso nao parece bom!\nVou dar isto para você colocar nos seus Pokémon.',
8:r'Esse Deserto de Haina é terrível.\nEstou vagando perdido aqui há...\r\nBem, acho que já faz um ano.\c\nQuando vou conseguir sair daqui?',
9:r'Ai! Arghhh!\c\nMais poeira nos olhos! O que eu nao daria\npor um par de Oculos de Deserto agora...',
})
