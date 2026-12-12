from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
fix={int(line.split(' ',1)[0]):line.split(' ',1)[1] for line in r'''239 Um tornado violento ataca os adversários\ne pode fazê-los hesitar.
245 Uma investida de velocidade estonteante.\nEste golpe sempre age primeiro.
246 Ataca com poder pré-histórico. Pode aumentar\ntodos os atributos do usuário de uma vez.
253 Ataca com um alvoroco por três turnos.\nNesse tempo, nenhum Pokémon adormece.
258 Invoca granizo por cinco turnos. Causa dano\na todos os Pokémon, exceto os do tipo Gelo.
264 Concentra a mente antes de dar um soco.\nFalha se o usuário for atingido antes.
274 Usa às pressas um golpe escolhido ao acaso\nentre os que os Pokémon aliados conhecem.
275 Cria raízes que restauram PS a cada turno.\nCom raízes no solo, nao pode ser trocado.
277 Uma barreira devolve ao alvo golpes como\nSemente Sanguessuga e os que alteram o estado.
296 Uma névoa de plumas envolve e fere o alvo.\nPode também reduzir o Atq. Esp. dele.
309 Um soco forte atinge o alvo como um meteoro.\nPode também aumentar o Ataque do usuário.
317 Pedregulhos atingem o alvo e limitam seus\nmovimentos, reduzindo sua Velocidade.
318 Ataca com escamas em pó levadas pelo vento.\nPode elevar todos os atributos do usuário.
342 Um golpe de cauda que pode envenenar o alvo.\nA chance de acerto crítico é maior.
347 O usuário se concentra em silêncio e acalma\no espírito, elevando o Atq. Esp. e a Def. Esp.
349 Uma danca mística cheia de vigor aumenta\no Ataque e a Velocidade do usuário.
369 Após atacar, o usuário recua depressa\ne dá lugar a outro Pokémon da equipe.
375 Por sugestao psíquica, o usuário transfere\nseus problemas de estado para o alvo.
376 Quanto menos PP restarem, mais forte o golpe.
397 O usuário faz um polimento no corpo para reduzir\no atrito. Sua Velocidade pode aumentar muito.
399 Libera uma aura terrível de pensamentos sombrios\nque pode fazer o alvo hesitar.
400 Corta o alvo assim que surge uma brecha.\nA chance de acerto crítico é maior.
413 O usuário recolhe as asas e investe em voo\nrasante. Também sofre bastante dano.
421 Corta com uma garra afiada feita de sombras.\nA chance de acerto crítico é maior.
424 Morde com presas em chamas. Pode fazer o alvo\nhesitar ou deixá-lo com uma queimadura.
426 Ataca com uma bola de lama compacta.\nPode também reduzir a precisao do alvo.
427 Corta o alvo com laminas de poder psíquico.\nA chance de acerto crítico é maior.
440 Uma lamina venenosa corta o alvo e pode\nenvenená-lo. A chance de acerto crítico é maior.
444 Pedras afiadas perfuram o alvo por baixo.\nA chance de acerto crítico é maior.
448 Ondas sonoras de uma tagarelice ensurdecedora\natingem o alvo e o deixam confuso.'''.splitlines()}
approve(112,fix,'Reescrita concisa segundo o original. Conferidos alvos, chances, turnos e demais efeitos.',ids=set(fix))
