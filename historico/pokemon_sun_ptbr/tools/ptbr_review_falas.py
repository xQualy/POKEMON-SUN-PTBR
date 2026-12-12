from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
def adjust(n,s):
 fix={int(l.split(' ',1)[0]):l.split(' ',1)[1] for l in s.splitlines()}
 approve(n,fix,'Fala comparada com o original. Revisao de sentido, voz, termos e divisao das linhas.',ids=set(fix))
adjust(98,r'''292 Prefiro meu esfregao à minha velha rabugenta.
326 Me chamar de bruxa? Que grosseria! Eu, tao boa!
397 Que horror... Por favor, nao machuque ninguém...
557 Cansei de computadores. Quero companhia de verdade.
581 He... Pesa esse título de Treinador de Elite...
585 Vou ensinar o beabá a esse novato que nunca vi.
657 Me venceu?! Como o mais forte pode perder?!
686 Com meus Pokémon, todo dia é divertido.
716 Hora de ir pra casa dar o carinho que merecem.
761 Nao emagreco! É só me mexer que já dá fome.
786 Meu limite é Estrela em Ascensao, por mais que tente.
812 Pra dar brilho, esfrego meus Pokémon 3 vezes ao dia.
921 Grave bem a verdadeira forca de um Colecionador!
925 ...Vamos duelar.
944 É, esses tais heróis nao servem pra nada...
956 Veja do que um Treinador de ponta de Kanto é capaz!
1006 Hi, hi! Fomos heróis mascarados pra valer!
1010 Vou soltar meus parceiros pra arrasar!
1021 Veja do que um Treinador de ponta de Kanto é capaz!''')
adjust(104,r'''184 Derrota mais derrota dá derrota em dobro!
693 Flexível como o bambu, vou me esquivar de tudo!
695 Flexível como o bambu, me esquivo até do trabalho!
712 Argh! Se fosse na danca, eu nunca perderia.
754 ...Guardando tudo pra mim, nao consigo te vencer.
761 Parabéns! Você passou numa provinha!
762 Parabéns! Você passou numa provinha!
810 Que raiva perder na quebra-corrente!
861 Também me chamam de loja de golpes!\c\n...Mas um Pokémon só pode saber quatro\ngolpes ao mesmo tempo.
932 Com forca total, há mesmo vitória ou derrota?
933 Com forca total, há mesmo vitória ou derrota?
934 Com forca total, há mesmo vitória ou derrota?''')
adjust(84,r'''145 De volta à luta! Ou melhor, ao canion! Zzt!\nTudo pronto pra grande prova de Hapu?''')
adjust(100,r'''61 Liga o Prado de Melemele à Baía de Kala’e.\nO cheiro salgado do mar enche a caverna.
119 Trilha natural que serpenteia entre árvores\ne leva ao lado leste da Ilha de Poni.''')
adjust(90,r'''130 O primeiro título de Campeao de Alola é seu!\nParabéns!\c\nAgradecemos a visita!''')
adjust(56,r'''98 [VAR BD00(0003,0000,0000)]Limite diário de presentes atingido.[VAR BD01]''')
adjust(35,r'''825 Cristaliza Poder Z e torna a Investida Trovao\nde Pikachu um Movimento Z exclusivo.
826 Cristaliza Poder Z e torna a Manilha Sombria\nde Decidueye um Movimento Z exclusivo.
828 Cristaliza Poder Z e torna a Ária Cintilante\nde Primarina um Movimento Z exclusivo.''')
