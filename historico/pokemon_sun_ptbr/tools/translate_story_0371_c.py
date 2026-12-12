from story_batch import put
from workbench import read,bank_path

texts={
131:'[VAR PKNAME(0000)] vive provando todas as Frutas![VAR 0114(002F)]',
132:r'[VAR PKNAME(0000)] sempre economiza\nno adubo do campo![VAR 0114(002F)]',
133:'[VAR PKNAME(0000)] planta Frutas muito bem![VAR 0114(002F)]',
134:r'[VAR PKNAME(0000)] dá tudo de si\nquando cuida dos campos![VAR 0114(002F)]',
135:r'[VAR PKNAME(0000)] vive arrancando ervas daninhas\naté quando nao estou olhando![VAR 0114(002F)]',
136:r'[VAR PKNAME(0000)] às vezes parece simplesmente\nesquecer de adubar o campo![VAR 0114(002F)]',
137:'[VAR PKNAME(0000)] parece gostar de arar o campo![VAR 0114(002F)]',
138:r'[VAR PKNAME(0000)] sempre rega tudo\ncom muito cuidado e dedicacao![VAR 0114(002F)]',
139:r'[VAR PKNAME(0000)] parece achar que nenhum\noutro Pokémon rega tao bem quanto ele![VAR 0114(002F)]',
140:'[VAR PKNAME(0000)] planta as Frutas bem alinhadas![VAR 0114(002F)]',
141:r'[VAR PKNAME(0000)] às vezes parece dar uma\nmordidinha numa Fruta quando ninguém olha![VAR 0114(002F)]',
142:'[VAR PKNICK(0000)] está muito bem![VAR 0114(002F)]',
143:r'Se eu tivesse que avaliar o nível de [VAR PKNICK(0000)]...\nDiria que subiu cerca de [VAR NUM3(0001)]![VAR 0114(002F)]',
144:r'Se eu tivesse que avaliar o nível de [VAR PKNICK(0000)]...\nDiria que subiu cerca de [VAR NUM3(0001)]!\c\nAcho que nao pode subir mais![VAR 0114(002F)]',
145:r'[VAR PKNICK(0000)] está muito bem!\c\nMas acho que seu nível nao pode subir mais![VAR 0114(002F)]',
164:'[VAR PKNICK(0000)] parece gostar da Ilha do Descanso.[VAR 0114(002F)]',
165:'[VAR PKNICK(0000)] parece estar relaxando![VAR 0114(002F)]',
166:'[VAR PKNICK(0000)] parece estar relaxando muito![VAR 0114(002F)]',
167:r'[VAR PKNICK(0000)] parece tao à vontade\nque nao seria possível relaxar mais![VAR 0114(002F)]',
168:r'[VAR PKNICK(0000)] parecia ter chegado\nao limite de calor que aguenta!\c\nMas parece ter se animado\nao ver seu rosto, hein?[VAR 0114(002F)]',
179:r'Boas-vindas!\nVocê chegou ao Poké Pelago!\c\nEstas ilhas desabitadas existem apenas\npara a diversao dos Pokémon.\c\nMas acho que devo me apresentar, hein?\nHa, ha! Que falta de educacao a minha!\c\nPode me chamar de Mohn!\nSou responsável por manter o Poké Pelago.[VAR 0114(0030)]',
180:r'E você é...[VAR TRNAME(0000)], certo?\c\nMuito bem!\nEntao vamos comecar![VAR 0114(002F)]',
181:r'Os Pokémon que você deposita nas Caixas\ndo PC podem vir livremente ao Poké Pelago\r\npara se divertir quando quiserem.\c\nAgora só temos uma pequena ilha\npara brincarem, mas, com sua ajuda,\r\nisso pode mudar muito em breve!\c\nEntao vamos comecar assim.\nPode recolher os Pokéfeijoes\r\nque caíram pelo chao da ilha?[VAR 0114(002F)]',
182:r'Os Pokémon adoram Pokéfeijoes.\nSao deliciosos e nutritivos!\c\nE também podem virar pés de Pokéfeijao,\ncomo aquele no meio da ilha.\c\nO que você pegou é um Pokéfeijao Comum.\nTambém há os raros Pokéfeijoes Estampados\r\ne até os Pokéfeijoes Arco-Iris!\c\nAdoro aprender na prática. E você?\nQue tal dar uma boa sacudida\r\nnaquele pé de Pokéfeijao e ver o que acontece?[VAR 0114(002F)]',
183:r'Sacuda o pé para derrubar Pokéfeijoes!\nRecolha os Pokéfeijoes para guardá-los!\c\nPronto, agora você já entendeu!\nViu? Nao é melhor aprender fazendo?\c\nDá para colher Pokéfeijoes uma vez por dia, mais ou menos.\c\nSe nao caírem mais Pokéfeijoes,\nespere um dia e tente de novo![VAR 0114(002F)]',
184:r'Coloque alguns dos Pokéfeijoes que colher\nna caixa de Pokéfeijoes da ilha, pode ser?\c\nAssim, os Pokémon que passeiam por aqui\npoderao comer sempre que tiverem fome![VAR 0114(002F)]',
185:r'Isso! Aquela é a caixa de Pokéfeijoes!\nVocê pode colocar Pokéfeijoes ali,\r\ne os Pokémon vao adorar.\c\nEspecialmente aqui na Ilha dos Feijoes.\nDeixar Pokéfeijoes na caixa pode até atrair\r\nPokémon selvagens para passear e brincar.[VAR 0114(002F)]',
186:r'Ah, sim! Mais uma coisa! Os Pokéfeijoes\nmais raros têm efeitos que duram mais.\r\nÉ bom lembrar disso!\c\nMas, desde que encha a caixa,\nprovavelmente vai dar tudo certo. Nao se preocupe!\c\nE, se quiser conversar comigo,\nnao precisa ter vergonha.\r\nÉ só passar na minha cabana da jangada![VAR 0114(002F)]',
187:r'Que bom ver você de novo!\nÉ um prazer receber você na minha cabana!\c\nEste é meu castelo particular desde\no dia em que decidi transformar estas\r\nilhas desabitadas num resort para Pokémon.\c\nEu mesmo construí este lugar e,\nse me permite dizer, ficou muito bom.\c\nTenho tudo de que preciso aqui\npara manter o Poké Pelago funcionando.[VAR 0114(002F)]',
188:r'Entao, [VAR TRNAME(0000)]!\c\nQuero pedir um favor a alguém\ncom tanto talento como Treinador.\c\nComo você viu, o Poké Pelago\nsó tem uma pequena ilha no momento.\c\nSe fosse um Pokémon, seria um filhote\nno Nv. 1 que acabou de sair do Ovo!\c\nPor isso, quero que você e seus Pokémon\najudem a desenvolver as ilhas daqui![VAR 0114(002F)]',
189:r'Desenvolver as ilhas significa basicamente\npreparar novas ilhas ou melhorar\r\nas instalacoes das ilhas já preparadas.\c\nVamos contar com a forca dos Pokémon\nnas suas Caixas para fazer o trabalho.\c\nAh, e vamos precisar de Pokéfeijoes Comuns!\nNao se esqueca deles!\r\nNinguém trabalha bem de barriga vazia![VAR 0114(002F)]',
190:r'Certo!\nPor enquanto é isso.\c\nMas me visite na Cabana da Jangada\nsempre que quiser ajuda para desenvolver ilhas![VAR 0114(002F)]',
191:r'Aqui é o Mohn!\nEu cuido de tudo aqui no Poké Pelago.[VAR 0114(002F)]',
192:'As melhorias na Ilha dos Feijoes terminaram![VAR BE05(0006)][VAR 0114(002F)]',
193:r'As melhorias na Ilha dos Feijoes terminaram![VAR BE05(0006)]\c\nAgora está perfeita!\nNao consigo imaginar como melhorar mais![VAR 0114(002F)]',
194:'As melhorias na Ilha da Fartura terminaram![VAR BE05(0006)][VAR 0114(002F)]',
195:'As melhorias na Ilha da Fartura terminaram![VAR BE05(0006)][VAR 0114(002F)]',
}
# The six explicit stat message triplets describe base-stat gains and caps.
bank=read(bank_path('story_text',371))
for base,en,pt,article in [(146,'HP','PS','Os'),(149,'Attack','Ataque','O'),(152,'Defense','Defesa','A'),(155,'Sp. Atk','Ataque Esp.','O'),(158,'Sp. Def','Defesa Esp.','A'),(161,'Speed','Velocidade','A')]:
    for j in range(3):
        assert ('base '+en) in bank['records'][base+j]['source']
    prefix=f'{article} {pt} de base de [VAR PKNICK(0000)]'
    gain=prefix+r' aument'+('aram' if en=='HP' else 'ou')+r'\ncerca de [VAR NUM3(0001)], eu diria.'
    texts[base]=gain+'[VAR 0114(002F)]'
    texts[base+1]=gain+r'\c\nAcho que nao pode aumentar mais![VAR 0114(002F)]'
    texts[base+2]=r'[VAR PKNICK(0000)] está muito bem!\c\nMas acho que nao vai conseguir aumentar\nmais '+('seus PS' if en=='HP' else ('sua ' if article=='A' else 'seu ')+pt)+' de base!'
put(371,texts)
