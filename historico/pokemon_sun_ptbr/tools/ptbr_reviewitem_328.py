from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
rs=read(bank_path('game_text',35))['records']
fix={int(line.split(' ',1)[0]):line.split(' ',1)[1] for line in r'''364 Invoca uma tempestade de areia por cinco\nturnos. Fere todos, menos os tipos Pedra,\nTerrestre e Aco. Eleva a Def. Esp. do tipo Pedra.
425 Um soco que pode reduzir a Defesa do alvo.\nFora da batalha, também quebra pedras.'''.splitlines()}
pairs={}
for r in rs[328:426]:
 if r['status']=='translated':pairs[(r['source'],r['target'])]=fix.get(r['id'],r['target'])
for r in rs:
 if r['status']=='translated' and (r['source'],r['target']) in pairs:fix[r['id']]=pairs[r['source'],r['target']]
approve(35,fix,'Comparacao bilíngue de descricoes de itens e duplicatas, incluindo intensidade, chance, condicoes, duracao e alcance.',ids=set(fix))
