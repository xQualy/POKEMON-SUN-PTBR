from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
rs=read(bank_path('game_text',112))['records']
fix={int(line.split(' ',1)[0]):line.split(' ',1)[1] for line in r'''315 O usuário ataca com forca total. O esforco\nreduz muito seu Atq. Esp.
323 O usuário ataca os adversários com jatos\nde água. Quanto menos PS tiver, menor\nserá o poder do golpe.
327 O usuário acerta o alvo com um forte soco\nde baixo para cima.
338 Ataca o alvo com uma árvore enorme.\nO usuário nao pode agir no turno seguinte.
345 Folhas misteriosas perseguem o alvo.\nEste ataque nunca erra.
350 O usuário atira de duas a cinco pedras duras\nseguidas contra o alvo.
354 O usuário ataca com forca total. O esforco\nreduz muito seu Atq. Esp.
366 Um vendaval aumenta a Velocidade do usuário\ne de seus aliados por quatro turnos.
367 Ao pressionar pontos de tensao, o usuário\naumenta muito um atributo seu ou de um aliado.
377 Por cinco turnos, impede os rivais de recuperar\nPS com golpes, Habilidades ou itens que\nestejam segurando.
381 Um canto dirigido ao céu impede os Pokémon\nadversários de conseguir acertos críticos\npor cinco turnos.
382 O usuário se antecipa e copia o golpe que\no alvo pretende usar, mas com mais poder.\nFalha se o usuário nao agir primeiro.'''.splitlines()}
pairs={}
for r in rs[315:387]:
 if r['status']=='translated':pairs[(r['source'],r['target'])]=fix.get(r['id'],r['target'])
for r in rs:
 if r['status']=='translated' and (r['source'],r['target']) in pairs:fix[r['id']]=pairs[r['source'],r['target']]
approve(112,fix,'Comparacao bilíngue de descricoes de golpes e duplicatas, incluindo intensidade, chance, condicoes, duracao e alcance.',ids=set(fix))
