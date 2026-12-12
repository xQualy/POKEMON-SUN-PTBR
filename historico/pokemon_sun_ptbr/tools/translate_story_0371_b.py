from story_batch import put
from workbench import read,bank_path

texts={
65:r'Esse [VAR PKNAME(0000)] selvagem parece feliz\npor receber um pouco da sua atencao!\c\nSabe, acho que ele pode se acomodar\ne decidir ficar por aqui!\c\nMuito bem! Que tal dar um dia a ele\ne voltar amanha para ver como está?[VAR 0114(002F)]',
66:'[VAR PKNICK(0000)] parece estar se divertindo![VAR 0114(002F)]',
67:'[VAR PKNAME(0000)] parece estar se divertindo![VAR 0114(002F)]',
93:r'[VAR PKNICK(0000)] parece querer brincar\ncom você, ou meus olhos me enganam!\r\nQue tal colocar na sua equipe qualquer hora?[VAR 0114(002F)]',
94:r'[VAR PKNAME(0000)] parece adorar\no Poké Pelago![VAR 0114(002F)]',
95:r'[VAR PKNAME(0000)] parece gostar muito\ndas batalhas Pokémon![VAR 0114(002F)]',
96:r'[VAR PKNAME(0000)] parece querer viver uma\naventura com você, se nao me engano!\c\nQue tal colocar na sua equipe qualquer hora?[VAR 0114(002F)]',
97:r'Vi [VAR PKNAME(0000)] e [VAR PKNAME(0001)]\nbrincando juntos numa boa. Numa boa mesmo.\r\nParece que os dois sao muito próximos![VAR 0114(002F)]',
102:'[VAR PKNAME(0000)] trouxe um Pokéfeijao para você![VAR 0114(002F)]',
103:'[VAR BE05(0002)]Você obteve um Pokéfeijao Comum![VAR BE05(0003)][VAR 0114(002F)]',
104:'[VAR BE05(0002)]Você obteve um Pokéfeijao Estampado![VAR BE05(0003)][VAR 0114(002F)]',
105:'[VAR BE05(0002)]Você obteve um Pokéfeijao Arco-Iris![VAR BE05(0003)]',
106:r'[VAR PKNAME(0000)] fica olhando com curiosidade\npara a Ilha do Treino.\c\nQue tal convidar para ir até lá?[VAR 0114(002F)]',
107:r'[VAR PKNAME(0000)] fica olhando com curiosidade\npara a Ilha do Descanso.\c\nQue tal convidar para ir até lá?[VAR 0114(002F)]',
108:r'Oh? O que é isso?\c\nParece que um Pokémon selvagem veio\nbrincar no Poké Pelago!\c\nAposto que foi a tentacao desses deliciosos\nPokéfeijoes que o trouxe correndo![VAR 0114(002F)]',
109:r'Esse [VAR PKNAME(0000)] selvagem parece ter\ngostado bastante deste lugar!\r\nParece até que já se sente em casa.\c\nNao tenho coragem de expulsá-lo tao feliz.\nQue tal deixar entrar para sua equipe?[VAR 0114(002F)]',
110:r'Entendo.\nÉ uma pena, mas a escolha é sua.\c\nSe mudar de ideia, me avise![VAR 0114(002F)]',
111:r'Suas Caixas estao transbordando de Pokémon!\c\nAbra espaco nas suas Caixas ou na\nsua equipe e depois fale comigo.[VAR 0114(002F)]',
112:r'Ah, que bom saber disso!\c\nCuide bem desse [VAR PKNAME(0000)]![VAR 0114(002F)]',
117:r'[VAR PKNAME(0000)] está se esforcando ao máximo\npara cuidar do campo![VAR 0114(002F)]',
118:r'[VAR PKNAME(0000)] parece gostar de ajudar\noutros Pokémon![VAR 0114(002F)]',
119:r'[VAR PKNAME(0000)] parece ótimo em proteger\nas Frutas dos Pokémon Inseto![VAR 0114(002F)]',
120:r'[VAR PKNAME(0000)] parece muito exigente\nquanto ao jeito de plantar Frutas![VAR 0114(002F)]',
121:r'Ao tentar proteger as Frutas dos\nPokémon Inseto, [VAR PKNAME(0000)] às vezes\r\nacaba fazendo uma bagunca no campo![VAR 0114(002F)]',
122:r'[VAR PKNAME(0000)] vive provando todas as Frutas!\nQue atrevimento![VAR 0114(002F)]',
123:r'[VAR PKNAME(0000)] parece gostar de regar\nas plantas de Frutas![VAR 0114(002F)]',
124:r'[VAR PKNAME(0000)] parece gostar de observar\no campo de Frutas crescendo![VAR 0114(002F)]',
125:r'[VAR PKNAME(0000)] parece ótimo em espantar\nPokémon Inseto antes que estraguem a colheita.[VAR 0114(002F)]',
126:r'Já peguei esse [VAR PKNAME(0000)] beliscando\nas Frutas da colheita algumas vezes![VAR 0114(002F)]',
127:r'[VAR PKNAME(0000)] sempre coloca bastante\nadubo na terra![VAR 0114(002F)]',
128:r'[VAR PKNAME(0000)] é muito bom em misturar\no adubo na terra![VAR 0114(002F)]',
129:r'[VAR PKNAME(0000)] tem jeito para arrancar\nas ervas daninhas do campo![VAR 0114(002F)]',
130:r'[VAR PKNAME(0000)] parece gostar bastante\nde cuidar dos campos![VAR 0114(002F)]',
}
bank=read(bank_path('story_text',371))
for i,r in enumerate(read(bank_path('game_text',87))['records'][:25]):
    source=bank['records'][68+i]['source']
    article='an' if r['source'] in ('Adamant','Impish') else 'a'
    assert source==f"[VAR PKNICK(0000)] has {article} {r['source']} Nature, huh?[VAR 0114(002F)]"
    texts[68+i]=f"[VAR PKNICK(0000)] tem Natureza {r['target']}, é?[VAR 0114(002F)]"
put(371,texts)
