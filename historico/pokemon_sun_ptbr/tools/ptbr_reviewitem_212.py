from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
rs=read(bank_path('game_text',35))['records']
fix={int(line.split(' ',1)[0]):line.split(' ',1)[1] for line in r'''216 Com este dispositivo especial ligado,\ntodos os Pokémon da equipe ganham\nPontos de Exp. nas batalhas.
219 Item para um Pokémon segurar. Anula\nefeitos que restringem o uso de golpes.\nSó pode ser usado uma vez.
223 Item para um Pokémon segurar. Dobra o\nvalor do prêmio em dinheiro se o portador\nparticipar da batalha.
228 Item para um Pokémon segurar. Garante\na fuga do portador em encontros com\nPokémon selvagens.
255 Item para um Pokémon segurar. O aroma\ndeste incenso pode desviar os ataques\ndirigidos ao portador.
258 Item para Cubone ou Marowak segurar.\nUma espécie de osso duro que aumenta\no Ataque.
267 Item para um Pokémon segurar. Oculos de\nlentes grossas que aumentam um pouco\no poder dos golpes especiais.'''.splitlines()}
pairs={}
for r in rs[212:270]:
 if r['status']=='translated':pairs[(r['source'],r['target'])]=fix.get(r['id'],r['target'])
for r in rs:
 if r['status']=='translated' and (r['source'],r['target']) in pairs:fix[r['id']]=pairs[r['source'],r['target']]
approve(35,fix,'Comparacao bilíngue de descricoes de itens e duplicatas, incluindo intensidade, chance, condicoes, duracao e alcance.',ids=set(fix))
