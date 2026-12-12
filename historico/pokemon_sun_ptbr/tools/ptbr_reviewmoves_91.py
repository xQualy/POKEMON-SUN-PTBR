from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
rs=read(bank_path('game_text',112))['records']
fix={int(line.split(' ',1)[0]):line.split(' ',1)[1] for line in r'''93 Uma leve onda de telecinese atinge o alvo\ne pode deixá-lo confuso.
94 Uma poderosa onda de telecinese atinge o alvo\ne pode reduzir a Def. Esp. dele.
118 O usuário balanca um dedo e estimula o cérebro\npara usar quase qualquer golpe ao acaso.
122 Uma lambida de língua comprida causa dano\nao alvo e pode deixá-lo paralisado.
130 No primeiro turno, o usuário recolhe a cabeca\ne aumenta a Defesa. No segundo, dá uma cabecada.
146 Uma sequência de socos ritmados atinge\no alvo e pode deixá-lo confuso.
150 O usuário só se debate e espirra água\npara todo lado, sem efeito algum...
152 Uma grande pinca golpeia o alvo.\nA chance de acerto crítico é maior.
156 O usuário dorme por dois turnos, recupera\ntodos os PS e cura seus problemas de estado.
160 O usuário assume o tipo do primeiro golpe\nda sua lista de golpes.'''.splitlines()}
pairs={}
for r in rs[91:161]:
 if r['status']=='translated':pairs[(r['source'],r['target'])]=fix.get(r['id'],r['target'])
for r in rs:
 if r['status']=='translated' and (r['source'],r['target']) in pairs:fix[r['id']]=pairs[r['source'],r['target']]
approve(112,fix,'Comparacao bilíngue de descricoes de golpes e duplicatas, incluindo intensidade, chance, condicoes, duracao e alcance.',ids=set(fix))
