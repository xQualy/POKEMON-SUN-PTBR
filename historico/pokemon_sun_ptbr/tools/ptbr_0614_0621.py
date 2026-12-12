from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
for part in r'''614
3 Essas joias sao incríveis. Têm poderes!\nAgora sim vou conseguir um namorado!
4 Será?\nA kahuna Olivia ainda nao tem namorado...
5 Hihihi... Hihihihi...\nPor minerais, meu amor nao é nada mínimo!\r\nSao o máximo entre todos os materiais!
#616
0 ... ... ...\c\nO colchao é mais firme do que parece.\nAqui dá pra dormir sem o peso das preocupacoes.
1 =Vocalizacao de Pokémon.
2,3,4,5 É um daqueles brinquedos de Stufful que se\nmexem! Fazem o maior sucesso entre as solteiras.
6 Sou kahuna da ilha, mas também sou uma\nmulher como qualquer outra, sabia?@
#617
0 Ei, jovem!\c\nSabia que com a Conexao Rápida dá pra se\nconectar num instante a alguém por perto?\c\nSó que, se tiver muito Treinador por aqui,\nnunca se sabe com quem você vai se conectar!
2 Todo mundo diz que quem vem a Malie\ntem que conhecer o jardim!
5 Aquela ali é a Usina de Reciclagem, viajante.\c\nPode visitar se tiver interesse, viu?\nSó achei bom avisar.
6 Grimer comem lixo.\c\nMas, se o lixo acaba, às vezes eles comecam\na dar mordidas nos prédios por perto.\c\nNós, da equipe de limpeza, temos que usar todo\no nosso talento pra manter a turma na linha!
8 Está procurando a Rota 10?\c\nPassei por lá e levei uma surra daquelas\naves Pokémon que vieram me atacar!\c\nSe vai mesmo pegar essa rota, prepare-se\nbem aqui em Malie antes de ir.
9 Nao sei se as aves Pokémon de Alola se sentem\nà vontade perto das pessoas...\r\nOu se sao agressivas mesmo!
10 Oi! Sou o policial camarada do bairro e nunca\nme canso de ensinar o caminho ao pessoal!\c\nEstá fazendo os testes, né, Treinador?\nSe subir por aqui, vai encontrar a biblioteca!
11 Sou o policial camarada do bairro! Nunca me\ncanso de ensinar o caminho ao pessoal.\c\nEntao, jovem Treinador em jornada de testes,\naqui vao umas dicas pra você!\c\nSe subir sempre em frente, vai chegar\nà biblioteca.\r\nÀ esquerda fica a Rota 10.\r\nSe descer, vai chegar à Rota 11!
12 =Vocalizacao de Pokémon.
13 =Vocalizacao de Pokémon.
14 =Vocalizacao de Pokémon.
#618
0 Ora, olá! Olá! Alola!@
1 Sabia que os Grimer de Alola nao sao nativos\nda regiao? Na verdade, sao o que chamamos\r\nde Pokémon naturalizados.\c\nComo aqui em Alola nao há tanto lodo e tanta\npoluicao para os Grimer consumirem, eles\r\nse adaptaram a comer lixo.\c\nComo retêm as toxinas dentro do corpo, eles\nnao exalam mau cheiro. Mas os cristais que\r\ncarregam sao extremamente venenosos!@
2 Tome!\nFaz tempo que quero te dar isto.@
3 Espero que tente completar a Pokédex.\nFaca isso pelo Rotom também!@
4 O mar leva tudo embora...\nAté os sentimentos que turvam a alma.\c\nÉ como uma boa Névoa Negra, que desfaz as\nmudancas nos atributos durante a batalha.
#619
0 Ei, @{garoto|garota} com o amuleto do desafio das ilhas!\n@{Seu Pokémon parece cansado|Seus Pokémon parecem cansados}!
1 Ei, @{garoto|garota} com o amuleto do desafio das ilhas!\n@{Seu Pokémon está saudável|Seus Pokémon estao saudáveis}!
2 Um onibus pode levar muita gente de uma vez\naonde cada um precisa ir.\c\nMas eu queria ver uma manada de Pokémon de\nMontaria, como Tauros, correndo a toda!
3 Eu estava passando perto daquela árvore e\num Pokémon caiu bem na minha cabeca!\r\nNem sei se chamo isso de sorte ou de quê.
4 Há um ponto de onibus aqui.\c\nQuer esperar o onibus para o\nObservatório de Hokulani?
5 Boas-vindas a bordo do Expresso Exeggutor!\c\nNosso histórico de seguranca é de matar!\nVamos, vamos! Pode subir!
#620
0 Ei, @{garoto|garota} com o amuleto do desafio das ilhas!\n@{Seu Pokémon parece cansado|Seus Pokémon parecem cansados}!
1 Ei, @{garoto|garota} com o amuleto do desafio das ilhas!\n@{Seu Pokémon está saudável|Seus Pokémon estao saudáveis}!
2 Eu era Nadador e evoluí. Agora sou um\nMontanhista que sabe nadar!\c\nAssim como eu, alguns Pokémon ganham outro\ntipo quando evoluem.
3 Está vendo essas folhas por aqui?\c\nOuvi dizer que na regiao de Kalos tem Pokémon\nque andam com essas folhas na boca.
4 A nossa guia de teste...\c\nEla disse que tinha uma confusao no Jardim de\nMalie e deixou a barricada do capitao sem vigia.
#621
2 =Vocalizacao de Pokémon.
3 =Vocalizacao de Pokémon.
4 =Vocalizacao de Pokémon.
5 =Vocalizacao de Pokémon.
6 =Vocalizacao de Pokémon.
7 Pode olhar, mas nao pode tocar!\c\nÉ... na verdade...\nPode tocar, mas nao pode pegar!\c\nTodos os Slowpoke desta praia estao sob os\ncuidados e a protecao da regiao de Alola!
8 =Vocalizacao de Pokémon.
9 =Vocalizacao de Pokémon.'''.strip().split('\n#'):
    n,v=part.split('\n',1)
    entries(int(n),v,'story_text')
