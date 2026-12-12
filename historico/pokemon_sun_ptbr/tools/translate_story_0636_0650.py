from story_batch import put
from workbench import read,bank_path
put(636,{
0:r'Você estendeu a mao para pegar\no Cristal Z do pedestal!',
1:r'Você obteve o Cristal Z do tipo Psíquico.\nO Psychium Z é seu!',
})
put(637,{0:r'Aquele santuário antigo em ruínas...\nO que será que aconteceu com ele no passado?'})
put(638,{
0:r'Ouvi dizer que este jardim foi projetado\npor pessoas que vieram de Johto para Alola.',
1:'Entao é isso! Achei que parecia meio exótico!',
2:r'Vamos, Slowpoke...\nVamos relaxar, está bem?\c\nBem...acho que você já vive relaxando, né?\nÉ devagar mesmo, Slowpoke!',
3:'Slooow!',
4:r'É um mapa do Jardim de Malie.\nParece que há algum tema no desenho?',
5:r'A água aqui é muito limpa, hein?\c\nSerá que todos os Pokémon estao\nescondidos na sombra das pedras?',
6:r'É proibido montar em Pokémon no jardim,\ncom excecao de Charizard.',
},preserved=(3,))
put(639,{
0:r'Obrigado por escolher o Expresso Exeggutor!\nQuer descer até a parada na base?',
1:r'Entao embarque no Expresso Exeggutor!\c\nNosso histórico de direcao segura é de matar!\nVamos, vamos. Suba!',
2:r'Entendido! É só me chamar\nquando quiser ir, está bem?',
3:'Maggggmar!',
4:r'Alola é tropical, mas os picos\ndas montanhas podem ser frios.\c\nTive a ideia esperta de trazer Magmar comigo!',
6:r'O pico do Monte Hokulani é o segundo ponto\nmais próximo do espaco na regiao de Alola!',
7:r'Com a ajuda dos Pokémon, consigo patrulhar\naté o pico de uma montanha!',
8:'Também há Pokémon no espaco? Uau!',
9:r'Uau! Vai descer a montanha a pé?\nÉ bem longe até a próxima parada de ônibus!',
10:'Ah, olá! Olá! Alola![VAR 0114(0034)]',
11:r'Sabe, existe um Pokémon chamado Minior.\c\nEle cai do espaco como uma estrela cadente.\c\nE os núcleos desses Minior parecem\nbrilhar em várias cores diferentes!\c\nNao parecem ser variantes regionais, mas\nainda assim é um fenômeno interessante.[VAR 0114(0034)]',
12:r'Tome!\nEu queria dar isto a você.[VAR 0114(0034)]',
13:r'Espero que tente completar sua Pokédex.\nPelo bem de Rotom também![VAR 0114(0034)]',
},preserved=(3,))
put(640,{0:r'Podemos transformar o calor do solo de Alola\nem eletricidade, sem gastar nada!\r\nUma verdadeira bencao da natureza!'})
texts={
0:r'Oh? Você é aquele Treinador que vive\npassando no Centro Pokémon, nao é?\c\nEste lugar pode estar em ruínas, mas\nainda é espetacular, nao acha?\r\nMesmo que agora nao haja nada para ver.\c\nNao consigo parar de pensar que este vazio\npode esconder a possibilidade de haver algo\r\naqui...Algo maravilhoso...',
1:r'Oh? Você é aquele Treinador que vive\npassando no Centro Pokémon, nao é?\c\nEste lugar pode estar em ruínas, mas\nainda é espetacular, nao acha?\r\nDeve haver algo para encontrar aqui...\c\nMas, mesmo que haja algo agora, isso pode\nesconder a possibilidade de que algo\r\nque deveria ter acontecido ainda nao aconteceu...',
}
put(644,texts)
for i in texts:
    assert read(bank_path('story_text',644))['records'][i]['source']==read(bank_path('story_text',648))['records'][i]['source']
put(648,texts)
