from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
rs=read(bank_path('game_text',112))['records']
fix={int(line.split(' ',1)[0]):line.split(' ',1)[1] for line in r'''459 Ataca com um poder que distorce até o tempo.\nO usuário nao pode agir no turno seguinte.
476 O usuário atrai a atencao com uma nuvem\nde pó irritante. Os adversários passam\na mirar apenas nele.
492 Usa a forca do alvo contra ele mesmo.\nQuanto maior o Ataque do alvo, mais forte\nserá este golpe.
496 O usuário canta para atacar. Se outros\nPokémon também usarem Canone, o poder\ndo ataque aumenta.
508 O usuário gira as engrenagens. Seu Ataque\naumenta e sua Velocidade aumenta muito.
509 Arremessa o alvo e forca outro Pokémon a\nentrar em seu lugar. Encerra a batalha\ncontra um único Pokémon selvagem.
510 Ataca os rivais com fogo e queima certos\nitens que eles seguram, como Frutas,\nimpedindo que sejam usados.
515 O usuário arrisca tudo e desmaia, mas causa\nao alvo dano igual aos PS que tinha.
518 Uma coluna de água atinge o alvo. Em conjunto\ncom Pacto de Fogo, o golpe fica mais forte\ne surge um arco-íris.
519 Uma coluna de fogo atinge o alvo. Em conjunto\ncom Pacto de Planta, o golpe fica mais forte\ne surge um vasto mar de fogo.
520 Uma coluna de plantas atinge o alvo.\nCom Pacto d'Água, o golpe fica mais forte\ne surge um vasto pantano.
525 Lanca o alvo longe e forca outro Pokémon a\nentrar em seu lugar. Encerra a batalha\ncontra um único Pokémon selvagem.
527 Uma rede elétrica atinge e envolve os\nadversários, reduzindo a Velocidade deles.'''.splitlines()}
pairs={}
for r in rs[459:531]:
 if r['status']=='translated':pairs[(r['source'],r['target'])]=fix.get(r['id'],r['target'])
for r in rs:
 if r['status']=='translated' and (r['source'],r['target']) in pairs:fix[r['id']]=pairs[r['source'],r['target']]
approve(112,fix,'Comparacao bilíngue de descricoes de golpes e duplicatas, incluindo intensidade, chance, condicoes, duracao e alcance.',ids=set(fix))
