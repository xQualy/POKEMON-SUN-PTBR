from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
fix={int(line.split(' ',1)[0]):line.split(' ',1)[1] for line in r'''36 O usuário se joga de corpo inteiro contra\no alvo sem cautela e também sofre dano leve.
39 O usuário balanca a cauda com graca. Os rivais\nbaixam a guarda e perdem Defesa.
51 Um jato de ácido corrosivo atinge os rivais\ne pode reduzir a Def. Esp. deles.
62 Um raio com as cores do arco-íris atinge\no alvo e pode reduzir seu Ataque.
66 O usuário agarra o alvo e se joga no chao\nsem cautela. Também sofre dano leve.
75 Folhas afiadas cortam os Pokémon adversários.\nA chance de acerto crítico é maior.
97 O usuário relaxa e deixa o corpo mais leve,\naumentando muito sua Velocidade.
113 Uma barreira de luz reduz o dano de ataques\nespeciais por cinco turnos.
114 Uma névoa anula as mudancas de atributos\nde todos os Pokémon em batalha.
115 Uma barreira de luz reduz o dano de ataques\nfísicos por cinco turnos.
133 O usuário esvazia a mente por um instante\ne esquece as preocupacoes. A Def. Esp. sobe muito.
138 Devora os sonhos do alvo adormecido e recupera\nPS equivalentes à metade do dano causado.
141 O usuário suga o sangue do alvo e recupera\nem PS metade do dano causado.
143 Ataca no segundo turno. Tem alta chance de\nacerto crítico e pode fazer o alvo hesitar.
158 O usuário morde forte com as presas frontais\nafiadas e pode fazer o alvo hesitar.
161 Ataca com três raios ao mesmo tempo. Pode\nqueimar, congelar ou paralisar o alvo.
162 Uma mordida forte com as presas frontais\nafiadas reduz os PS do alvo pela metade.
165 Ataque desesperado usado só quando faltam PP.\nTambém causa um pouco de dano ao usuário.
173 Só pode ser usado durante o sono do usuário.\nO barulho forte pode fazer o alvo hesitar.
177 Ataca o alvo com um redemoinho de ar.\nA chance de acerto crítico é maior.
183 Um soco de velocidade estonteante.\nEste golpe sempre age primeiro.
190 Joga tinta no rosto ou nos olhos do alvo.\nTambém pode reduzir a precisao dele.
196 Uma rajada de ar gelado atinge os adversários\ne reduz a Velocidade deles.
203 Resiste a qualquer ataque com pelo menos 1 PS.\nO uso seguido aumenta a chance de falha.
209 O usuário dá uma investida elétrica no alvo\ne pode deixá-lo paralisado.
212 O usuário fixa um olhar sombrio e paralisante\nno alvo, impedindo que ele fuja.
223 O usuário concentra toda a forca num soco.\nSe acertar, deixa o alvo confuso.
226 O usuário dá lugar a um Pokémon da equipe\ne passa a ele suas mudancas de atributos.
229 O giro remove efeitos como os de Amarrar,\nEmbrulho, Semente Sanguessuga e Espinhos.
238 Golpe duplo com os antebracos cruzados.\nA chance de acerto crítico é maior.
314 Vento afiado como navalha corta os rivais.\nA chance de acerto crítico é maior.
420 Congela blocos de gelo num instante e os lanca\nno alvo. Este golpe sempre age primeiro.
452 O usuário bate com seu corpo robusto no alvo\ne também sofre bastante dano.
461 O usuário desmaia. O Pokémon que entra em\nseu lugar recupera todos os PS e fica livre\nde problemas de estado.
466 Uma rajada de vento repulsivo atinge o alvo\ne pode elevar todos os atributos do usuário.
470 Usa poder psíquico para igualar a Defesa e a\nDef. Esp. de ambos pela média de cada uma.
471 Usa poder psíquico para igualar o Ataque e o\nAtq. Esp. de ambos pela média de cada um.
478 Cria uma área onde os itens que os Pokémon\nseguram perdem o efeito por cinco turnos.
499 Ataca com uma bola de lama especial e anula\ntodas as alteracoes de atributos.
521 Após atacar, o usuário recua depressa\ne dá lugar a outro Pokémon da equipe.
528 Envolto em eletricidade, o usuário atinge\no alvo e também sofre um pouco de dano.
529 O usuário gira como uma broca e atinge o alvo.\nA chance de acerto crítico é maior.
539 Uma onda de choque negra como a noite atinge\no alvo e pode reduzir a precisao dele.
541 A cauda dura do usuário atinge o alvo\nde duas a cinco vezes seguidas.
556 Grandes estalactites de gelo caem com forca\nsobre o alvo e podem fazê-lo hesitar.
562 Um arroto causa dano ao alvo. Para usá-lo,\né preciso comer a Fruta que se está segurando.
567 Leva o alvo para pedir doces ou travessuras\ne acrescenta o tipo Fantasma aos tipos dele.
570 Ataca tudo ao redor e recupera em PS metade\ndo dano causado aos atingidos.
594 Lanca estrelas no alvo de duas a cinco vezes\nseguidas. Este golpe sempre age primeiro.
601 Absorve energia. No próximo turno, aumenta\nmuito o Atq. Esp., a Def. Esp. e a Velocidade.
612 Golpes repetidos endurecem os punhos. Cada\nacerto aumenta o Ataque do usuário.
616 O usuário reúne a energia da terra e a concentra\nnos Pokémon adversários para causar dano.
618 O usuário ataca os adversários com inúmeros\nfeixes de luz de um azul intenso e brilhante.
621 Com seus muitos bracos, ataca várias vezes e\nignora golpes como Protecao e Detectar.\nA Defesa do usuário diminui.
673 O usuário se concentra a fundo. No turno\nseguinte, seu ataque será um acerto crítico.
683 Troca a Velocidade do usuário com a do alvo.
685 Cura o problema de estado do alvo. Se der\ncerto, o usuário também recupera PS.
691 O usuário esfrega as escamas do corpo todo\ne ataca os rivais com um barulho enorme.\nApós o ataque, sua Defesa diminui.
711 Usa um prisma para disparar lasers potentes.\nO usuário nao pode agir no turno seguinte.
718 Envolto em energia, o usuário atinge o alvo.\nA Memória que segura define o tipo do golpe.'''.splitlines()}
approve(112,fix,'Descricao de golpe comparada ao original e encurtada. Condicoes, turnos, efeitos e alvos preservados.',ids=set(fix))
