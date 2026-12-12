"""Special move tutors and Pokemon Center dialogue."""
from story_batch import put
from workbench import read, bank_path

put(366,{
0:r'O golpe mais forte do tipo Dragao\nse chama Meteoro do Dragao.\c\nQuer que eu ensine esse golpe\nao seu Pokémon?',
1:r'Entendo... Golpes fortes demais\npodem ser difíceis de usar.',
2:r'Este Pokémon pode aprender o golpe, mas\né preciso cumprir uma condicao.\c\nEle precisa ter o máximo\nde amizade com você.\c\nSó posso ensinar o golpe depois\nque esse laco estiver completo.',
3:r'Nenhum dos Pokémon que estao com você\npode aprender este golpe...\c\nVolte quando tiver um Pokémon\nque possa aprendê-lo!',
4:r'Escolha o Pokémon que vai\naprender este golpe.',
5:'Ah, este Pokémon nao pode aprender este golpe.',
6:r'Ah, isto é um Ovo.\nNao posso ensinar o golpe a um Ovo.',
7:'Ah, este Pokémon já conhece Meteoro do Dragao.',
8:r'Meteoro do Dragao é mesmo\no golpe mais forte do tipo Dragao.\c\nMas usá-lo reduz bastante\no Atq. Esp. do usuário.',
})
put(367,{
0:r'Deixe-me adivinhar! Quer que eu ensine\nAscensao do Dragao ao seu Pokémon, certo?',
1:r'Parece que você nao tem Rayquaza, o único\nPokémon que aprende Ascensao do Dragao.',
2:'Volte sempre que precisar da minha ajuda.',
3:r'A qual Pokémon você quer\nque eu ensine o golpe?',
4:r'Esse Pokémon nao aprende Ascensao do Dragao.\nSó Rayquaza pode aprender esse golpe.',
5:r'Nunca ouvi falar de um Ovo\nque usa Ascensao do Dragao!',
6:r'Esse Rayquaza já aprendeu\nAscensao do Dragao.',
7:r'Quer que eu ensine Ascensao do Dragao\na esse seu [VAR PKNAME(0000)]?',
8:r'Ascensao do Dragao é um golpe poderoso\nque só Rayquaza pode usar.\c\nDizem que é tao forte que até\num enorme meteoroide pode ser despedacado\r\ncom um único ataque.',
})
put(368,{
0:r'É meu dever solene ensinar um golpe\na Pokémon Míticos.\c\nMesmo de férias, posso ensinar um golpe\nao seu Pokémon Mítico.\c\nO que acha?',
1:r'Uau! Seu Pokémon já conhece\no golpe que posso ensinar!',
2:r'Que pena! Poderia ensinar um golpe\nse você estivesse com Keldeo ou Meloetta.',
3:r'Posso ensinar um golpe ao seu Pokémon Mítico.\nO que acha?',
4:'Fale comigo de novo se mudar de ideia.',
5:'Nem eu posso ensinar meus golpes a um Ovo!',
6:r'Esse Pokémon nao pode aprender\nos golpes que ensino!',
7:r'Hum? Esse Pokémon já conhece\no golpe que posso ensinar!',
8:r'Hum... Esse Pokémon nao parece\nter energia para batalhar...',
9:r'[VAR PKNICK(0000)] aprendeu\n[VAR MOVE(0001)]!',
10:r'O quê?\n[VAR PKNICK(0000)] está...',
11:r'[VAR PKNICK(0000)] se decidiu a batalhar\ne assumiu a Forma Resoluta!',
16:r'A qual Pokémon você quer\nque eu ensine um golpe?',
})
put(369,{
0:r'Dedico o resto da minha vida\na ajudar jovens Treinadores a crescer.\c\nQuero ensinar os golpes supremos\na tantos sucessores quanto puder.\c\nPosso ensiná-los\naos seus Pokémon também?',
1:r'Posso ensinar os golpes supremos\naos seus Pokémon?',
2:r'Jovem Treinador, os Pokémon que estao\ncom você nao podem aprender esses golpes.\c\nConfira com atencao a lista\ndos Pokémon que podem aprendê-los.',
3:r'Jovem Treinador, venha me visitar\nquando quiser.',
4:r'Bem, diga a qual Pokémon\ndevo ensinar.',
5:r'Jovem Treinador, esse Pokémon\nnao pode aprender um golpe supremo.\c\nConfira com atencao a lista\ndos Pokémon que podem aprendê-los.',
6:r'Jovem Treinador, nao posso\nensinar um golpe a um Ovo.',
7:r'Jovem Treinador, o laco desse Pokémon\ncom você ainda nao é forte o bastante.\c\nEle poderá aprender o golpe\nquando esse laco for forte.',
8:r'Jovem Treinador, esse Pokémon\njá conhece o golpe supremo.',
9:r'Posso ensinar [VAR MOVE(0001)]\na [VAR PKNAME(0000)]?',
10:r'Pokémon que podem aprender\nos golpes supremos...\c\nOs ardentes Pokémon do tipo Fogo:\nCharizard, Typhlosion, Blaziken, Infernape,\nEmboar, Delphox e Incineroar!\c\nOs inquietos Pokémon do tipo Água:\nBlastoise, Feraligatr, Swampert, Empoleon,\nSamurott, Greninja e Primarina!\c\nOs tranquilos Pokémon do tipo Planta:\nVenusaur, Meganium, Sceptile, Torterra,\nSerperior, Chesnaught e Decidueye!\n',
})

# These four entries are the same complete move-learning UI in each tutor.
reference=read(bank_path('story_text',365))['records']
for bank,first in ((366,9),(367,9),(368,12),(369,11)):
    rows=read(bank_path('story_text',bank))['records']
    texts={}
    for offset in range(4):
        original=reference[11+offset]
        row=rows[first+offset]
        assert row['source'].replace(r'\n',' ')==original['source'].replace(r'\n',' '),(bank,row['id'])
        texts[row['id']]=original['target']
    put(bank,texts)

put(370,{
0:r'Bom dia! Boas-vindas ao Centro Pokémon.\nQuer que seus Pokémon descansem?',
1:r'Olá! Boas-vindas ao Centro Pokémon.\nQuer que seus Pokémon descansem?',
2:r'Boas-vindas ao Centro Pokémon. Está tarde!\nQuer que seus Pokémon descansem?',
3:'Entao vou ficar com seus Pokémon por alguns segundos.',
4:r'Obrigada por esperar!\nSeus Pokémon estao com a saúde restaurada.',
5:'Esperamos ver você de novo!',
6:r'Feliz aniversário!\c\nEspero que continue visitando o Centro Pokémon\npor muitos e muitos anos!\c\nAgora, quer que seus Pokémon descansem?',
7:r'Ah... Parece que seus Pokémon podem\nestar infectados com Pokérus.\c\nPouco se sabe sobre Pokérus, exceto\nque é uma forma de vida microscópica\r\nque se prende aos Pokémon.\c\nDizem que, enquanto infectados,\nos Pokémon se desenvolvem muito bem.',
8:'Feliz aniversário, [VAR TRNAME(0000)]!',
9:r'Espero que este seja um ano maravilhoso\npara você, [VAR TRNAME(0000)]. Todos os dias!',
10:r'Ah, [VAR TRNAME(0000)]!\nHoje é um dia especial!\c\nSei que estou um dia adiantada, mas feliz aniversário!',
11:'Primeiro, vamos restaurar a saúde dos seus Pokémon.',
12:r'Visite um Centro Pokémon sempre que\nos PS dos seus Pokémon estiverem baixos.\c\nE, se pretende ir a lugares afastados,\nlembre-se de comprar um estoque\r\nde Pocoes no PokéMercado também.\c\nBoa sorte por ai, Treinador!',
13:r'Pronto! Todos felizes e saudáveis!\nBoa sorte e cuide-se!',
14:r'Você voltou, [VAR TRNAME(0000)]!\c\nParece que as coisas poderiam ter sido melhores.\nDescanse um pouco antes de sair de novo.\c\n...[VAR 0114(0004)]',
15:r'Assim está melhor! Você e seus Pokémon\nestao cheios de energia!\c\nMas, sabe... quando eles ficam sem energia\ne os PS comecam a baixar muito...\c\nO sensato é o Treinador voltar para casa\ne deixá-los se recuperar. Certo?\c\nAgora vá se divertir![VAR 0114(0004)]',
})
