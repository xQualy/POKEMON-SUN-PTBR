from story_batch import put
from text_codec import make_branch
from workbench import read,bank_path
names={r['source']:r['target'] for r in read(bank_path('game_text',36))['records']}
put(391,{
0:r'Boas-vindas à Escola de Treinadores!\nSou a diretora.',
1:r'Que honra para mim e para a escola!\c\nQuem diria que nossos ensinamentos formariam\nnao apenas um capitao, mas também um campeao da Liga!',
2:r'Mas, apesar das suas grandes conquistas,\naposto que ainda nao aprendeu tudo\r\no que a Escola de Treinadores tem a ensinar, hein?\c\nEntao permita que a própria diretora\ndê uma aula especial de nível avancado!',
3:r'Como diz o ditado, até um tolo pode dar\num bom conselho ao sábio que souber ouvir.\c\nPosso ter perdido, mas siga meu conselho e use\nisto. É um dos meus itens favoritos.',
4:r'Se seu Pokémon segurar uma '+names['King’s Rock']+r',\nseus ataques podem fazer o adversário hesitar.\c\nE é tudo o que posso ensinar.\nFico feliz por ter encontrado você aqui.',
5:'Se eu vencer '+make_branch('GENDBR',0xFF,'ele','ela')+r', isso significa que\na diretora da escola é mais forte que um campeao.\c\nE, mesmo que perca, poderemos nos orgulhar\nde ter ajudado a formar um campeao.\c\nAh, é bom demais! Bom demais! Ho, ho, ho!\nNao consigo tirar esse sorriso bobo do rosto!',
6:'Ops. Nada. Nao disse nada.',
})
texts={
0:r'É só um por cliente, e isso está escrito em pedra!\nEntao, o que me diz? Vai comprar ou nao?',
5:'Nao, obrigado',
6:'Sim, '+make_branch('GENDBR',0xFF,'senhor','senhora')+r'! Que exemplar petrificante de [VAR iCOLOR2(0000)]\n[VAR ITEM2(0000)], hein!\c\nVai pagar $[VAR 0209(0001,002C)] por ele?',
7:'Sim, vou levar',8:'Nao, obrigado',
9:r'Você já comprou esse, nao foi?\nEu disse um por cliente. Está escrito em pedra!',
10:r'Um Fóssil guarda nosso passado petrificado para sempre!\nÉ valioso demais para dar desconto a quem nao tem grana!',
11:r'Este é um achado raro que a dona da loja, Olivia,\ntrouxe lá da regiao de Sinnoh para ajudar\r\na difundir os Pokémon Fósseis.\c\nÉ um Fóssil do resistente Pokémon Cabecada,\nque usava sua cabeca dura para atacar em batalha.\c\nÉ muito precioso, entao cuide bem dele.',
12:r'Este é um achado raro que a dona da loja, Olivia,\ntrouxe lá da regiao de Unova para ajudar\r\na difundir os Pokémon Fósseis.\c\nÉ um Fóssil do Pokémon Prototartaruga,\nque se acredita ser um ancestral dos Pokémon Tartaruga.\c\nNao se encontra aqui em Alola,\nentao cuide muito bem dele.',
13:r'Este é um achado raro que a dona da loja, Olivia,\ntrouxe lá da regiao de Unova para ajudar\r\na difundir os Pokémon Fósseis.\c\nÉ um Fóssil do Pokémon Primeira Ave,\nque se acredita ser um ancestral dos Pokémon Ave.\c\nNao se encontra aqui em Alola,\nentao cuide muito bem dele.',
14:r'Este é um achado raro que a dona da loja, Olivia,\ntrouxe lá da regiao de Sinnoh para ajudar\r\na difundir os Pokémon Fósseis.\c\nÉ um Fóssil do resistente Pokémon Escudo,\nque usava sua cabeca dura para se proteger.\c\nÉ muito precioso, entao cuide bem dele.',
15:r'Fósseis fazem bastante sucesso aqui em Alola.\nNunca se sabe quando o estoque vai acabar!',
}
bank=read(bank_path('story_text',396))
for i in range(1,5): texts[i]=names[bank['records'][i]['source']]
put(396,texts)
