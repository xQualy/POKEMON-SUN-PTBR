from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
rs=read(bank_path('game_text',35))['records']
fix={int(line.split(' ',1)[0]):line.split(' ',1)[1] for line in r'''638 Espelho misterioso que revela a verdade\ne faz um Pokémon voltar à sua forma\noriginal.
639 Item para um Pokémon segurar. Se sofrer\num golpe supereficaz, seu Ataque e seu\nAtq. Esp. aumentam bastante.
704 Adorno que retrata um Pokémon misterioso,\nvenerado há muito tempo como divindade\nguardia de Alola.
707 Baú incrivelmente leve e prático. Nele\ncabem todas as pecas de roupa que\nestao à venda.
711 Fóssil de um Pokémon pré-histórico\nterrestre. Parece a marca de uma dobra\nde pele em forma de vela.
718 Com esta bicicleta dobrável, você pode\nse deslocar a mais que o dobro da\nvelocidade normal.
735 Dispositivo especial da Corporacao Devon\nque detecta a presenca de Pokémon\nescondidos.
743 Dois ingressos para o espetáculo\nastronomico do Centro Espacial de\nMossdeep.
773 Pedra dotada de um poder inexplicável.\nFaz com que os Pokémon que seguram uma\nMegapedra megaevoluam em batalha.
842 Vara de Pesca feita pela Capita Lana.\nLance a linha sobre pilhas de pedras\nsubmersas para pescar Pokémon selvagens.
846 Faz Pokémon selvagens pedirem mais ajuda.\nAumenta a Velocidade do portador se for\nintimidado. Só pode ser usado uma vez.
849 Pedra que faz certas espécies de Pokémon\nevoluir. Tem o desenho inconfundível de\num floco de neve.
850 Ao digitar certos números neste pager,\nvocê pode chamar Pokémon de Montaria\nnum instante.
852 Pao frito típico de Alola. Pode ser usado\numa vez para curar todos os problemas\nde estado de um Pokémon.
860 Cartao misterioso com um pedido para\nvocê ir a um dos quartos da pousada\nda Rota 8, em Akala.
879 Item para um Pokémon segurar. Prolonga\no efeito do campo criado por um golpe\nou pela Habilidade do portador.
880 Item para um Pokémon segurar. Evita que\no portador sofra os efeitos do contato\ndireto com o alvo.'''.splitlines()}
pairs={}
for r in rs[601:921]:
 if r['status']=='translated':pairs[(r['source'],r['target'])]=fix.get(r['id'],r['target'])
for r in rs:
 if r['status']=='translated' and (r['source'],r['target']) in pairs:fix[r['id']]=pairs[r['source'],r['target']]
approve(35,fix,'Comparacao bilíngue de descricoes de itens e duplicatas, incluindo intensidade, chance, condicoes, duracao e alcance.',ids=set(fix))
