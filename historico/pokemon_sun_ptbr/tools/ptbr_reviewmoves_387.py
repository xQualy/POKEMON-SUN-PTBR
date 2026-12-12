from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
rs=read(bank_path('game_text',112))['records']
fix={int(line.split(' ',1)[0]):line.split(' ',1)[1] for line in r'''387 Só funciona se o usuário já tiver usado todos\nos outros golpes que conhece nesta batalha.
396 Dispara uma rajada de aura do fundo do corpo\ncontra o alvo. Este ataque nunca erra.
398 Um braco ou tentáculo coberto de veneno\nperfura o alvo e pode envenená-lo.
405 O usuário vibra e gera uma onda sonora que\ncausa dano e pode reduzir a Def. Esp. do alvo.
406 Da boca bem aberta do usuário sai uma onda\nde choque que atinge o alvo.
416 O usuário investe com toda a sua forca\ncontra o alvo e nao pode agir no próximo turno.
429 O corpo polido do usuário emite um clarao\nque atinge o alvo e pode reduzir sua precisao.
439 O usuário lanca uma rocha enorme contra\no alvo e nao pode agir no turno seguinte.
445 O usuário encanta os Pokémon adversários\ndo sexo oposto ao seu, reduzindo muito\no Atq. Esp. deles.
456 O usuário convoca os subordinados para curá-lo\ne recupera até metade dos seus PS máximos.
457 O usuário dá uma cabecada arriscada com\nforca total e também sofre dano severo.'''.splitlines()}
pairs={}
for r in rs[387:459]:
 if r['status']=='translated':pairs[(r['source'],r['target'])]=fix.get(r['id'],r['target'])
for r in rs:
 if r['status']=='translated' and (r['source'],r['target']) in pairs:fix[r['id']]=pairs[r['source'],r['target']]
approve(112,fix,'Comparacao bilíngue de descricoes de golpes e duplicatas, incluindo intensidade, chance, condicoes, duracao e alcance.',ids=set(fix))
