from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
for part in r'''85
0 Hora da minha entrada triunfal no ringue!\nNao há batalha que eu nao possa vencer!
5 Vou entrar no calor da batalha! ♪\nTomara que eu nao perca a calma! ♪
10 T-tomara que meus Pokémon fiquem bem...
15 Curvem-se diante dos meus poderosos parceiros!
20 Ora, ora, ora... Quem eu esmago primeiro?
25 Meu folego nao tem fim, feito uma cordilheira\nque vai até perder de vista!
30 Vou enfrentar vocês sem truques!\n...Até porque ganho de qualquer um na esperteza...
35 O segredo desta batalha é escolher bem\nquem derrubar primeiro.
40 Nao é mano a mano? To nem aí!\nEncaro qualquer um!
45 Pois eu vou é ganhar essa batalha aqui,\nviu só o que estou dizendo?
50 Este taco pode parecer meio fora de lugar,\nmas fique tranquilo que nao vou usá-lo como arma.
55 Acho que agora todo aquele treino do dia a dia\nvai valer a pena. ♪
60 Eita, que por aqui o povo inventa cada batalha\ndiferente, viu?
65 Vim de tao longe até Alola só de tanta vontade\nde experimentar a Batalha Real.
70 E neste canto, um Zelador...
75 Ah, você parece um adversário de peso!\nEsta batalha vai valer a pena!
80 Será que um Cavalheiro deveria mesmo disputar\nbatalhas tao selvagens?
85 Criei alguns Pokémon só pra Batalha Real.
90 Estou em ascensao, mas meu técnico disse\npra eu nao voar perto demais do sol.
95 Seja qual for a batalha, meus Pokémon\nsao invencíveis!
100 Vivo por aí, sem rumo, mas quando entro numa\nbatalha, a coisa fica feia.
105 O pessoal gosta mesmo é do meu sorriso\ne dos meus músculos. ♪
110 Meus clientes estao sorrindo. Parece que\nvou conseguir fechar o contrato.
115 Quem sabe a Batalha Real me ajuda a aliviar\no estresse do trabalho.
120 Muito prazer. Como pode ver, sou um bandido.\nMas vou dar o meu melhor!
125 Lá vou eu! Vou mostrar do que uma mulher\ndecidida é capaz!
130 Se eu só trabalhar o tempo todo, vou à loucura.\nVai ser bom mudar um pouco de ares.
135 Batalhar aqui também é uma boa propaganda\npra minha empresa.
140 É a oportunidade perfeita pra mostrar\ntudo o que sei fazer!
145 Nunca recuo diante de um adversário!\nÉ isso que faz um Treinador de Elite!
150 Até que enfim chegou a minha vez de te mostrar\ncomo batalha um Treinador de verdade!
155 Pra uma garota como eu, é difícil entrar\nnesse clima de luta livre.
160 Vim de longe pra entrar neste ringue!\nA vitória será minha!
165 O guia disse que as batalhas daqui sao uma\nnovidade divertida demais.
170 Já sao 60 anos torcendo pano sujo!\nÉ muito tempo de carreira.
175 Tenho orgulho da forca dos meus Pokémon!\nAcho que aqui é o lugar ideal pra eles.
180 Acredite se quiser, já fui lutador. Agora mesmo\nparece que voltei aos meus tempos de glória!
190 Parece que enfim chegou a minha vez.
195 No ringue, é agora ou nunca!\nDerrube tudo o que aparecer pela frente!
200 Boas-vindas ao meu palco! Este vai ser\no melhor show da minha vida!
205 Vou vencer até me tornar a elite da elite\ndos Treinadores!
210 Deixe eu apresentar minha equipe pra lá\nde quente.
215 Vim investigar se há espaco pra alguma\nmalandragem durante a Batalha Real.
220 Ah, entao você é o objeto do meu experimento?
225 Será que um mestre de caratê como eu devia\nse aventurar em outra arte marcial assim...?
230 Este palco é perfeito pra mim. Adoro ser\no centro das atencoes!
235 Muito bem, agora vou com tudo!
240 O quê? Acha que pode me derrotar?\nNao me faca rir!
245 Tremam de medo e se encolham diante\ndos Pokémon que criei.
250 Vou te dar a melhor batalha da história!'''.strip().split('\n#'):
    n,v=part.split('\n',1)
    entries(int(n),v,'game_text')
