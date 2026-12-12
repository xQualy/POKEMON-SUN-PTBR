from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
from collections import defaultdict
import re
updates=defaultdict(dict)
for row in r'''392.53 Sou a rainha dos bufês!\c\nA imperatriz de todos os bufês do mundo...
396.10 Um Fóssil guarda o passado para sempre!\nÉ precioso demais pra dar desconto a um pé-rapado!
396.12 Olivia, a dona da loja, trouxe esta raridade\nde Unova para ajudar a divulgar\r\nos Pokémon Fósseis.\c\nÉ um Fóssil do Pokémon Prototartaruga,\npossível ancestral dos Pokémon Tartaruga.\c\nNao dá para encontrá-lo aqui em Alola.\nCuide muito bem dele.
397.19 Também usa Pokémon de Montaria pra viajar?\c\nÉ divertido e bem prático, mas tome\ncuidado para evitar acidentes.\c\nCuide-se, jovem Treinador.
399.13 Só entre nós...\c\nUma vez, ao criarmos novos jogos, pediram\nque eu inventasse diferencas entre as versoes...\r\nFiquei de queixo caído!\c\nMas, no fim, fico feliz de ter ajudado.
404.20 Somos tao fofas que pensamos em fazer a\npropaganda e vender um monte! ♪
408.6 Ah, com licenca?\nO que pensa que está fazendo?\c\nContratamos este grandao como caddie.\c\nEstamos no meio de algo importante,\nentao que tal parar de encher?
423.5 Quero que você herde meus estilos de batalha!
424.11 UB-05. Codinome “Glutton”.\nSim, sim, posso falar sobre ela.\c\nTem um apetite assustador.\nÉ capaz de devorar montanhas!\c\nOs relatos indicam um único exemplar.\c\nNanu deve estar levando a criatura para\no fundo da Caverna da Determinacao.\c\nMas a Caverna da Determinacao fica bem longe.\c\nSiga pelo Caminho Antigo de Poni e avance\naté passar pelo Prado de Poni.\c\nÉ lá que fica a Caverna da Determinacao.\c\nDeve ser difícil chegar até lá,\nmas peco que dê o seu melhor.@
426.75 Desculpe! É só um hábito meu!\nMas deixe isso pra lá. Temos uma emergência!\c\nMe avisaram que viram outra Ultracriatura!\c\nDesta vez, foi na Ilha de Melemele.\nDesculpe, vamos ter que adiar o banquete!@
428.67 Sim, é possível! Aliás, é isso mesmo, chefe!\c\nSoube que viram outra Ultracriatura!\c\nDesta vez, foi na Ilha de Akala!\nVamos ter que adiar o banquete de novo!@
430.42 Esses monstros nao vêm porque querem.\nEles nao querem ficar aqui.\c\nSentem o cheiro familiar e acham que uma\nfenda vai se abrir. Que vao voltar pra casa.@
432.26 Folga paga?! Quer dizer... férias de verdade?!@
449.8 Quando fui rebaixado a este cargo,\ntive uma revelacao.\c\nQue falta me faz aquele título de respeito!@
454.16 Esse Metronomo é essencial para quem\nquer captar a cancao do futuro!\c\nMas nao sei usá-lo em batalha!\nVocê vai ter que achar o ritmo por conta própria!
457.32 Comeca a disputa com o Poder Z no máximo!
458.3 Que inteligência para uma crianca!@
459.11 Mas acho que já conheco bem você.\nConfio em você pra mostrar o mundo a ele.@
460.2 Antes de partir, a senhorita Lílian\nme pediu um último favor.\c\nQueria que eu explicasse por que ela\ne a mae precisaram ir para Kanto.@
460.12 Mas, segundo os registros, para separá-lo\ndo Pokémon usaram seu Teletransportador\r\ne um Sistema de Separacao Celular.@
470.1 Que tal usar meu Hipertreinamento para\nmelhorar os atributos do seu Pokémon?
476.7 Acariciar um Pokémon fofinho é a melhor\nsensacao do mundo. Tenho certeza disso.\c\nCom carinho no Pokécuidado, seus Pokémon\nse esforcam mais por você nas batalhas!\c\nDá até pra curar problemas de estado,\ncomo envenenamento!
476.9 @.\nAfaste-se um pouco e deixe comigo.\c\nO velho kahuna Hala vai domar esse Tauros bravo!@
476.10 Boas-vindas ao lenco!\c\nAh... digo, boas-vindas à loja de roupas!\c\nE tome, fique com este lenco!
477.0 O oceano ao redor de Alola parece infinito,\nmas, gracas ao ótimo sistema de balsas,\r\nvocê chega à próxima ilha num instante!
477.3 Cabe aos capitaes apoiar todos que\nparticipam do desafio das ilhas.\r\nÉ claro que temos de ser Treinadores fortes.@
485.8 Hum...\c\nNao gosto de ver Pokémon se machucando\nem batalhas... Mas vou assistir por você.@
535.10 Esse Pokéboneco parece ter sido muito amado...
588.1 Está vendo meu Sudowoodo?\c\nEle tem Natureza Despreocupada.\nPor isso, adora Malasada Azeda.'''.strip().splitlines():
 key,t=row.split(' ',1)
 n,i=map(int,key.split('.'))
 r=read(bank_path('story_text',n))['records'][i]
 vs=iter(re.findall(r'\[VAR [^\]]+\]',r['source']))
 t=re.sub('@',lambda m:next(vs),t)
 assert next(vs,None)==None,key
 updates[n][i]=t
for n,v in updates.items():approve(n,v,'Revisao contextual de sentido, voz, termos, linhas e concordancia em relacao ao inglês.','story_text',set(v))
