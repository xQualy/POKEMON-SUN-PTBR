from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
rs=read(bank_path('game_text',35))['records']
fix={int(line.split(' ',1)[0]):line.split(' ',1)[1] for line in r'''135 Orbe de brilho intenso. Quando Dialga\no segura, aumenta o poder de seus golpes\ndos tipos Dragao e Aco.
136 Orbe de belo brilho. Quando Palkia o segura,\naumenta o poder de seus golpes dos tipos\nDragao e Água.
140 Papel de carta para agradecer a alguém.\nDê a um Pokémon para que ele faca\na entrega.
145 Papel de carta com uma ponte levadica\nvermelha de cor vibrante. Dê a um\nPokémon para que ele faca a entrega.
155 Fruta para Pokémon comerem. Se um Pokémon\na segurar, poderá recuperar 10 PS por\nconta própria durante a batalha.'''.splitlines()}
pairs={}
for r in rs[116:212]:
 if r['status']=='translated':pairs[(r['source'],r['target'])]=fix.get(r['id'],r['target'])
for r in rs:
 if r['status']=='translated' and (r['source'],r['target']) in pairs:fix[r['id']]=pairs[r['source'],r['target']]
approve(35,fix,'Comparacao bilíngue de descricoes de itens e duplicatas, incluindo intensidade, chance, condicoes, duracao e alcance.',ids=set(fix))
