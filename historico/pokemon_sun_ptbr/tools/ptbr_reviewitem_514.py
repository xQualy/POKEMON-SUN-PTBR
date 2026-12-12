from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
rs=read(bank_path('game_text',35))['records']
fix={int(line.split(' ',1)[0]):line.split(' ',1)[1] for line in r'''517 Guarda registros do Pokéathlon. Cartao\nque mostra quantas vezes seus Pokémon\nse atrapalharam.
536 Bola de cristal encontrada numa escavacao.\nÉ uma pedra muito bonita, coberta de terra\ne fragmentos de rocha.
538 Misteriosa massa evolutiva. Aumenta a\nDefesa e a Def. Esp. do Pokémon que a\nsegura se ele ainda puder evoluir.
541 Item para um Pokémon segurar. O portador\nflutua no ar até ser atingido. Quando\nisso acontece, o item estoura.
547 Item para um Pokémon segurar. Se um\nataque atingir o portador, ele será\ntrocado por outro Pokémon.
572 Fóssil de um Pokémon pré-histórico que\nvivia no mar. Parece ser parte das\ncostas dele.
573 Fóssil de um Pokémon pré-histórico que\nvivia nos céus. Parece ser parte da\nasa dele.'''.splitlines()}
pairs={}
for r in rs[514:601]:
 if r['status']=='translated':pairs[(r['source'],r['target'])]=fix.get(r['id'],r['target'])
for r in rs:
 if r['status']=='translated' and (r['source'],r['target']) in pairs:fix[r['id']]=pairs[r['source'],r['target']]
approve(35,fix,'Comparacao bilíngue de descricoes de itens e duplicatas, incluindo intensidade, chance, condicoes, duracao e alcance.',ids=set(fix))
