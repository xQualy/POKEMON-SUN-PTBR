from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
rs=read(bank_path('game_text',112))['records']
fix={int(line.split(' ',1)[0]):line.split(' ',1)[1] for line in r'''255 Libera de uma só vez a energia guardada com\nAcumular. Quanto mais energia armazenada,\nmais poderoso será o ataque.
256 O usuário absorve a energia de Acumular.\nQuanto mais energia tiver armazenado,\nmais PS recupera.
273 No turno seguinte, o usuário ou seu substituto\nrecupera uma quantidade de PS equivalente\nà metade dos PS máximos do usuário.
278 O usuário recicla um item que segurava e\njá usou em batalha para poder usá-lo de novo.
282 Derruba o item que o alvo segura e impede\nseu uso nesta batalha. Causa mais dano\nse o alvo estiver segurando um item.
286 Os adversários ficam impedidos de usar golpes\nque o usuário também conhece.
292 Com as palmas abertas, o usuário golpeia\nde duas a cinco vezes seguidas.
297 O usuário cobre o alvo de plumas, reduzindo\nmuito o Ataque dele.
299 Chute com maior chance de acerto crítico.\nTambém pode causar uma queimadura.
302 O usuário agita os bracos espinhosos com\nviolência e pode fazer o alvo hesitar.
312 Um aroma suave cura todos os problemas\nde estado dos Pokémon da equipe.'''.splitlines()}
pairs={}
for r in rs[246:315]:
 if r['status']=='translated':pairs[(r['source'],r['target'])]=fix.get(r['id'],r['target'])
for r in rs:
 if r['status']=='translated' and (r['source'],r['target']) in pairs:fix[r['id']]=pairs[r['source'],r['target']]
approve(112,fix,'Comparacao bilíngue de descricoes de golpes e duplicatas, incluindo intensidade, chance, condicoes, duracao e alcance.',ids=set(fix))
