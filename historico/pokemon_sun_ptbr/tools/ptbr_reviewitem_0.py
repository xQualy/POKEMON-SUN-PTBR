from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
rs=read(bank_path('game_text',35))['records']
fix={int(line.split(' ',1)[0]):line.split(' ',1)[1] for line in r'''1 A Poké Bola de melhor desempenho.\nCaptura qualquer Pokémon selvagem sem falhar.
4 Dispositivo usado para capturar Pokémon\nselvagens. É lancado como uma bola e acomoda\no Pokémon confortavelmente em seu interior.
8 Uma Poké Bola diferente. Quanto menor o nível\ndo Pokémon selvagem, maior a chance de captura.
9 Uma Poké Bola diferente, mais eficaz com\nespécies de Pokémon que você já capturou.
10 Uma Poké Bola diferente que fica mais eficaz\na cada turno da batalha.
12 Uma Poké Bola um tanto rara, criada como\nlembranca de um evento.
16 Uma Poké Bola bastante rara, feita para\ncomemorar uma ocasiao especial.
20 Remédio em spray de uso único que\ndescongela um Pokémon.
43 Suco de Frutas 100% puro. Restaura\n20 PS de um Pokémon ferido.
50 Doce cheio de energia que faz um Pokémon\nsubir um nível na hora.
54 Especialidade secreta do Velho Castelo.\nCura todos os problemas de estado de\num Pokémon. Só pode ser usada uma vez.'''.splitlines()}
pairs={}
for r in rs[0:63]:
 if r['status']=='translated':pairs[(r['source'],r['target'])]=fix.get(r['id'],r['target'])
for r in rs:
 if r['status']=='translated' and (r['source'],r['target']) in pairs:fix[r['id']]=pairs[r['source'],r['target']]
approve(35,fix,'Comparacao bilíngue de descricoes de itens e duplicatas, incluindo intensidade, chance, condicoes, duracao e alcance.',ids=set(fix))
