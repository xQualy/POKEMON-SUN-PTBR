from story_batch import put
from text_codec import make_branch
from workbench import read,write,bank_path
young=make_branch('GENDBR',0xFF,'meu jovem','minha jovem')
names={r['source']:r['target'] for r in read(bank_path('game_text',36))['records']}
texts={
0:r'Boas-vindas à Antiguidades das Eras.\nEsta é uma loja de antiguidades muito seleta.',
1:r'Há apenas um exemplar de cada tesouro\nque você encontra em nossa loja.',
7:'Nao, obrigado',
8:r'Boas-vindas à Antiguidades das Eras.\nEsta é uma loja de antiguidades muito seleta.\c\nRecebemos mercadorias novas hoje, caso queira\nolhar. O dono pode explicar melhor.\c\nÉ o cavalheiro ao meu lado.',
9:r'[VAR ITEM2(0000)]?\c\nCusta $[VAR 0209(0001,002C)].\nGostaria de comprar?',
10:'Sim, por favor',11:'Nao, obrigado',
12:'Desculpe, '+young+r', mas parece que\nnao temos mais esse item em estoque.',
13:'Desculpe, '+young+r', mas parece que\nvocê nao tem dinheiro suficiente.',
14:r'Adquirimos esse item em particular\nna regiao de Sinnoh.\c\nOuvi dizer que tem alguma relacao com\num Pokémon que governa o tempo.\c\nAgradecemos sua compra e esperamos\nque visite nossa loja de novo.',
15:r'Adquirimos esse item em particular\nna regiao de Sinnoh.\c\nOuvi dizer que tem alguma relacao com\num Pokémon que controla o espaco.\c\nAgradecemos sua compra e esperamos\nque visite nossa loja de novo.',
16:r'Adquirimos esse item em particular\nna regiao de Sinnoh.\c\nOuvi dizer que tem alguma relacao com\num Pokémon que vive no Mundo Distorcido.\c\nAgradecemos sua compra e esperamos\nque visite nossa loja de novo.',
17:r'Adquirimos esse item em particular\nna regiao de Hoenn.\c\nOuvi dizer que tem alguma relacao com\num Pokémon que governa a terra.\c\nAgradecemos sua compra e esperamos\nque visite nossa loja de novo.',
18:r'Adquirimos esse item em particular\nna regiao de Hoenn.\c\nOuvi dizer que tem alguma relacao com\num Pokémon que governa o mar.\c\nAgradecemos sua compra e esperamos\nque visite nossa loja de novo.',
19:'Volte quando quiser.',
20:r'Esta loja...é para verdadeiros colecionadores.\nTreinadores comuns nao precisam dos nossos artigos.\c\nEu pensaria bem antes de comprar,\npara nao gastar dinheiro à toa.',
21:r'Duvido que alguma das nossas antiguidades\nseja útil para você, jovem Treinador.\c\nEu pensaria bem antes de comprar,\npara nao gastar dinheiro à toa.',
22:r'Ah...sim, recebemos algumas novidades...\c\nMas nao sei se é algo de que\num Treinador como você realmente precise.',
23:r'Eu pensaria bem antes de comprar,\npara nao gastar dinheiro à toa.',
32:'Nao, obrigado',
33:r'[VAR ITEM2(0000)]?\nO preco é $[VAR 0209(0001,002C)].',
34:'Vou levar',35:'Nao, obrigado',
36:r'Ah, desculpe.\nParece que esse está esgotado.',
37:r'Sim, claro.\nEntao traga dinheiro suficiente.',
38:r'Sim, consegui esse na regiao de Sinnoh.\c\nDizem que tem alguma relacao com um Pokémon\nligado ao universo.\c\nEntao aquele pessoal da Skull atacou\no caminhao de entregas a caminho da loja...\r\nMostrei a eles quem manda, mas...\c\nbem, foi uma confusao enorme,\ne eles acabaram levando minha mercadoria.\c\nE pensar que isso aconteceu bem aqui em Hau’oli...\c\nNao tenho tempo de ir atrás dela de novo,\nmas, se encontrar, pode ficar com ela.',
39:r'Certo, certo.\nVolte quando quiser.',
40:r'Sim, consegui esse na regiao de Sinnoh.\c\nDizem que tem alguma relacao com um Pokémon\nligado ao universo.',
}
bank=read(bank_path('story_text',452))
for i in [2,3,4,5,6,24,25,26,27,28,29,30,31]:
    texts[i]=names[bank['records'][i]['source']]
put(452,texts)
put(453,{
0:r'Boas-vindas à Gracidea.\nFique à vontade para olhar.',
1:r'Obrigado por visitar a Gracidea.\c\nAceite este presente como agradecimento\npela sua preferência.',
2:r'Esta é a flor Gracidea, que inspirou\no nome da nossa marca.\c\nÉ uma forma de expressar nossa gratidao\naos clientes que nos escolhem.\c\nOuvi dizer que as flores Gracidea também\ntêm efeito sobre um certo Pokémon.\c\nEsperamos continuar contando\ncom sua preferência.',
})
put(454,{
0:r'E aí, Treinador!\nPode me chamar de Future.\c\nDizem que sou uma máquina de fazer som,\ncapaz de criar os sucessos do futuro próximo.\c\nE esta aqui do meu lado é minha parceira, Hit.',
1:'Ruff ruff!',
2:r'Pokémon Filhote podem ser meio distraídos,\nviver latindo à toa por aí,\r\nmas seus belos gritos sao imbatíveis!',
3:'Rauuuuuu!',
4:r'Viu? Gracas a esta garota esperta e à sua bela\nvoz, compor músicas novas é moleza!\c\nSei que provavelmente nem preciso perguntar, mas...\nVocê já ouviu falar de mim, né?',
5:'Nunca ouvi',6:'Até hoje, nao',
7:r'Uau! Que notícia ruim para você!\nVocê está por fora das novidades!',
8:r'Vou fazer todo mundo saber quem sou!\nSe nao for pelas músicas, será pelas batalhas!',
9:'Tudo bem',10:'Prefiro continuar sem saber',
11:r'Bem, quando quiser sentir o gostinho\ndo futuro, pode voltar quando quiser!',
12:r'Era essa melodia que eu queria ouvir!\nEspero que esteja tudo pronto para enfrentar Future!',
13:r'Viu isso, Hit?\nQue Treinador incrível!\c\nAcho que essa batalha me deu a melodia\ndo meu próximo sucesso!',
14:'Raaauuu!',
15:r'Olha só! Até Hit está se animando!\nEla costuma ser tao tranquila com tudo!\c\nVou dar um presentinho para agradecer\npor essa dose de inspiracao!',
16:r'Esse Metronomo é uma ferramenta essencial\npara quem quer captar a cancao do futuro!\c\nMas nao sei usar isso em batalhas!\nVocê vai ter que descobrir esse ritmo por conta própria!',
17:r'Minha música vai moldar o futuro!\nEsse é o meu sonho!',
18:'Ruff!',
},preserved=(1,3,14,18))
put(455,{
2:r'Ah, nao...\nParece que nosso estoque de Frutas está baixo.\c\nÉ melhor pedir outra entrega\ndos campos de Frutas...',
3:r'Ela está demorando mais que de costume hoje...\nSerá que se distraiu pelo caminho?',
4:'Brr!',
5:r'Aquela Delibird pertence ao fazendeiro\nque cuida dos campos de Frutas.\c\nEla ajuda a entregar as Frutas\nque eles cultivam e colhem nos campos.',
6:'Brr brrrd!',
7:r'Obrigado pelo trabalho!\nVocê trouxe as Frutas direitinho.',
8:'Brrr!',
9:r'...Espere um momento.\nMas isto nao é uma Fruta.\c\nImagino que tenha pegado pelo caminho,\nmas nao faz parte do nosso pedido.\c\nQue tal levar de volta para casa?',
10:'Brr?',11:'Brr!',
12:'Delibird está oferecendo algo para você!',
13:'Aceitar',14:'Nao aceitar',15:'Brr brrd!',16:'Por que nao aceita?',17:'Brr!',
18:r'Que ave gulosa! Se sobram Frutas,\nela engole tudo em segundos.\c\nMas parece que até ela sabe que nao\ndeve engolir um Sino de Concha!',
19:r'Agora temos o bastante por um bom tempo.\nNao vamos precisar de entregas por enquanto.',
},preserved=(4,6,8,10,11,15,17))
# Keep the original Grimer vocalization intact.
p=bank_path('story_text',446)
b=read(p)
r=b['records'][41]
r.update(target=r['source'],status='preserved',reason='Vocalizacao original de Grimer preservada.')
write(p,b)
