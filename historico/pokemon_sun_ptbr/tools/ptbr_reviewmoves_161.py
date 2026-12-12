from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
rs=read(bank_path('game_text',112))['records']
fix={int(line.split(' ',1)[0]):line.split(' ',1)[1] for line in r'''168 Ataca e rouba o item que o alvo segura.\nSe o usuário já estiver segurando um item,\nnao consegue roubar nada.
180 O usuário descarrega seu rancor e tira 4 PP\ndo último golpe usado pelo alvo.
186 Com um beijo doce e angelical, o usuário\ndeixa o alvo confuso.
187 O usuário sacrifica metade dos seus PS\nmáximos para elevar o Ataque ao máximo.
194 Se o usuário desmaiar após usar este golpe,\nquem o derrotou também desmaia. O uso\nseguido aumenta a chance de falha.
201 Por cinco turnos, a tempestade de areia fere\ntodos, menos os tipos Pedra, Terrestre e Aco.\nEleva a Def. Esp. dos Pokémon de Pedra.
215 O toque suave de um sino cura os problemas\nde estado de todos os Pokémon da equipe.
216 Quanto mais o usuário gosta de seu Treinador,\nmais forte fica este ataque com forca total.
218 Quanto menos o usuário gosta de seu Treinador,\nmais forte fica este ataque com forca total.
219 Por cinco turnos, um campo de protecao\nimpede problemas de estado.
227 O usuário pede bis e obriga o alvo a repetir\no mesmo golpe por três turnos.
228 O poder do ataque dobra se o alvo estiver\nsendo substituído por outro Pokémon.'''.splitlines()}
pairs={}
for r in rs[161:246]:
 if r['status']=='translated':pairs[(r['source'],r['target'])]=fix.get(r['id'],r['target'])
for r in rs:
 if r['status']=='translated' and (r['source'],r['target']) in pairs:fix[r['id']]=pairs[r['source'],r['target']]
approve(112,fix,'Comparacao bilíngue de descricoes de golpes e duplicatas, incluindo intensidade, chance, condicoes, duracao e alcance.',ids=set(fix))
