from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
rs=read(bank_path('game_text',112))['records']
fix={int(line.split(' ',1)[0]):line.split(' ',1)[1] for line in r'''603 Hora Feliz dobra o valor do prêmio em\ndinheiro recebido após a batalha.
614 Também atinge os adversários que estao no ar\ne os derruba no chao.
617 Com o poder da Flor Eterna, o usuário dispara\num forte feixe de luz. Ele também sofre\nbastante dano.
636 O Poder Z desperta rancores antigos que\naprisionam o alvo. O poder varia conforme\no golpe original.
656 Com seu Poder Z, o usuário cria um lugar\nencantador e brinca à vontade com o alvo.\nO poder varia conforme o golpe original.
658 Pikachu usa seu Poder Z para se envolver no\nmáximo de eletricidade possível e saltar\nsobre o alvo com toda a forca.
666 Restaura até metade dos PS máximos do alvo.\nSe houver grama no campo, restaura mais PS.
674 As engrenagens aumentam o Ataque e o\nAtq. Esp. dos aliados que têm a Habilidade\nMais ou a Habilidade Menos.
676 A bola de pólen explode ao atingir um inimigo.\nSe o alvo for um aliado, a bola de pólen\nrestaura os PS dele.
695 Com seu Poder Z, Decidueye cria inúmeras\nflechas e as dispara no alvo com forca total.
696 Incineroar usa o Poder Z para fortalecer o\ncorpo e se lancar contra o alvo com forca total.
697 Primarina usa o Poder Z para invocar água em\nabundancia e atacar o alvo com toda a forca.
698 Com o Poder Z, o Pokémon Espírito da Terra\nreúne a energia de Alola e ataca com forca\ntotal, reduzindo muito os PS do alvo.
699 Com o Poder Z, Marshadow atinge o alvo com\nsocos e chutes seguidos e com forca total.
700 Com o Poder Z, Alolan Raichu ataca com\nforca total e deixa o alvo paralisado.
701 O Poder Z revela o potencial de Snorlax.\nEle move seu corpo enorme com energia\ne ataca o alvo com forca total.
702 Com o Poder Z, Eevee recebe a energia de\nseus amigos evoluídos e aumenta muito\nseus atributos.
703 Com o Poder Z, Mew ataca com forca total.\nO campo fica carregado de energia psíquica.
705 O usuário dispara um raio poderoso.\nO esforco reduz muito seu Atq. Esp.
713 Atinge o alvo com a forca de um meteoro,\nindependentemente das Habilidades dele.
714 Ataca o alvo com um raio sinistro,\nindependentemente das Habilidades dele.
719 Pikachu de boné usa o Poder Z para reforcar\ne liberar uma descarga elétrica. A chance\nde acerto crítico é maior.'''.splitlines()}
pairs={}
for r in rs[603:720]:
 if r['status']=='translated':pairs[(r['source'],r['target'])]=fix.get(r['id'],r['target'])
for r in rs:
 if r['status']=='translated' and (r['source'],r['target']) in pairs:fix[r['id']]=pairs[r['source'],r['target']]
approve(112,fix,'Comparacao bilíngue de descricoes de golpes e duplicatas, incluindo intensidade, chance, condicoes, duracao e alcance.',ids=set(fix))
