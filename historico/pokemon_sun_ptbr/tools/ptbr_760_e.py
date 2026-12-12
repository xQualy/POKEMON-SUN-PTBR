from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
entries(760,r'''
500,501 Enfrentei Pokémon selvagens\n@ vez@{|es}!
502,503 Defendi meu título da Liga\n@ vez@{|es}!
504,505 Usei golpes supereficazes\n@ vez@{|es}!
506,507 Usei Movimentos Z @ vez@{|es}!
508,509 Fiz @ @{Troca|Trocas} por conexao!
510,511 Depositei Pokémon no GTS\n@ vez@{|es}!
514,515 Fiz @ @{Troca Surpresa|Trocas Surpresa}!
516,517 Troquei Pokémon pelo GTS\n@ vez@{|es}!
518,519 Juntei @ @{Pokéfeijao|Pokéfeijoes}!
520,521 Colhi Frutas @ vez@{|es}\nno Poké Pelago!
522,523 Juntei @ peca@{|s} de roupa!
524,525 Já gastei $@!
526,527 Já usei @ PB!
528,529 Já peguei @ Pokémon!
530,531 Já choquei @ Ovo@{|s}!
532,533 Fiz carinho em Pokémon @ vez@{|es}!
534,535 Dei @ @{Pokéfeijao|Pokéfeijoes}\naos Pokémon!
536,537 Dei apelidos a Pokémon\n@ vez@{|es}!
538,539 Montei em Pokémon @ vez@{|es}!
540,541 Meus Pokémon ganharam @\nPontos de Exp. em um só dia!
542,543 Peguei @ Pokémon num dia só!
544,545 Fiz @ Pokémon evoluírem\nnum dia só!
546,547 Meus Pokémon derrotaram @ Pokémon\nnum dia só!
548,549 Batalhei @{contra apenas|contra} @\nTreinador@{|es} num dia só!
550,551 Minha Praca Festival está no nível @!
552,553 Participei de @ @{missao|missoes}!
554,555 Já recebi @ estabelecimento@{|s}\nna Praca Festival!
556,557 Interagi com visitantes da Praca Festival\n@ vez@{|es}!
558,559 Gastei @ MF na Praca Festival!
560,561 Encontrei Pokémon Brilhantes\n@ vez@{|es}!
562,563 Ganhei na Loteria ID @ vez@{|es}!
564,565 Usei PP Up em Pokémon\n@ vez@{|es}!
566,567 Troquei de roupa @ vez@{|es}!
568,569 Usei o Leitor QR @ vez@{|es}!
570,571 Tirei @ foto@{|s}!
572,573 @\c\nValeu!
574,575 @\c\nNao é?
576,577 Vamos escolher um destes três recordes\npra ver quem ganha?
578,579 Uaaaaau!\c\nNeste momento, me sinto assim...\n@
580,581 Iuuuupi!\c\nNeste momento, me sinto assim...\n@
582,583,598,599,644,645,694,695 O quê?
584,585 Entre as pessoas de @,\nquero conhecer alguém com recordes incríveis\r\ne nível alto em Batalhas!
586,587 Entre as pessoas de @,\nquero conhecer alguém com recordes incríveis\r\ne nível alto em Trocas!
588,589 Entre as pessoas de @,\nquero conhecer alguém com recordes incríveis\r\ne nível alto em Bens Materiais!
590,591 Entre as pessoas de @,\nquero conhecer alguém com recordes incríveis\r\nde carinho e de Pokéfeijoes dados a Pokémon\r\ne nível alto em Cuidados!
592,593 Entre as pessoas de @,\nquero conhecer alguém com grandes feitos em\r\num só dia e nível alto em Esforco Diário!
594,595 Entre as pessoas de @,\nquero conhecer alguém com recordes incríveis\r\nna Praca Festival e nível alto na categoria\r\nPraca.
596,597 Entre as pessoas de @,\nquero conhecer alguém com recordes incríveis\r\nem várias atividades e nível alto na categoria\r\nDiversos.
600,601,634,635,646,647 Já vou indo!
602,603 @\n@, deixa eu te chamar de mestre!
604,605 @\n@, vamos ser amigos?
606,607 @\n@, você está mandando bem!
608,609 @\nOi, sou @.\c\nQue bom te ver, @.
610,611 Responda sem rodeios!\c\nNa categoria @, fico acima ou\nabaixo do meio da sua lista VIP?
612,613 Responda sem rodeios!\c\nNa categoria @, fico acima ou\nabaixo do meio da lista de visitantes?
614,615 Impressionante!\c\n@
616,617 Olhe bem!\c\n@
618,619 Desculpe.\c\nSurgiu um imprevisto.\nFale comigo de novo mais tarde.
620,621 Estamos com fome.\nLeve a gente a um lugar com comida gostosa.
622,623 Quero fazer compras.\nPode me indicar uma boa loja?
624,625 Me leve a um lugar onde os Pokémon\npossam se divertir!
626,627 Me leve a um lugar onde eu possa ver gente\nque sabe mesmo o que faz.
628,629 Me leve a um lugar pra eu me mimar um pouco!
630,631 Me leve a um lugar cheio de emocao!
632,633 Me leve a um lugar que seja a minha cara!
636,637 Que pena.\c\nNeste momento, me sinto assim...\n@
638,639 ...\c\n@ é um lugar muito legal!\c\nNeste momento, me sinto assim...\n@
640,641 ...\c\n@...\nHummm. Nao era bem o que eu esperava.\c\nNeste momento, me sinto assim...\n@
642,643 Encontre quem responda\n“@”\r\nà pergunta\r\n“@”
648,649 ...\c\n@, eu queria mesmo te conhecer.\c\nNeste momento, me sinto assim...\n@
650,651 ...\c\n@, nao era bem isso!\c\nNeste momento, me sinto assim...\n@
652,653 @\c\nOlá, @.\c\nVou direto ao ponto.\n@
654,655 Será que eu amo alguém?
656,657 Qual é o meu lugar na família?
658,659 Com quem costumo fazer amizade?
660,661 Como eu descreveria meu jeito de ser?
662,663 O que faco no meu tempo livre?
664,665 O que faco da vida?
666,667 O que eu faria se soubesse de um segredo?
668,669 O que as regras significam pra mim?
670,671 Corro atrás dos meus sonhos ou encaro a realidade?
672,673 O que é mais importante na minha vida?
674,675 A que quero me dedicar?
676,677 O que procuro numa pessoa?
678,679 O que acho que está mais em alta em Alola?
680,681 O que acho mais divertido em Pokémon?
682,683 Qual é minha regiao favorita de Pokémon?
684,685 Há quanto tempo jogo Pokémon?
686,687 =Pausa de diálogo.
688,689 Muito bem!\n@
690,691 Minha resposta é...\n@@@.
692,693 Errou!\n@
696,697 Quero saber mais sobre você, @.\c\nMe conte!\n@@@
698,699 Entendi.\n@
700,701 Ah, que pena.\n@
702,703 Valeu por participar de\n@!
704,705 Quero repetir a dose com você!
706,707 @, parabéns por chegar\nao nível @!
708,709 Minha Praca Festival está no nível @!\nContinue assim!
710,711 Minha Praca Festival está no nível @!\nVou dar tudo de mim pra nao perder!
712,713 Olhe só o que estou usando!\n@.\r\nDemais, né?
714,715 Nao é?\c\nQuando consegui esta peca aqui, @,\nfoi assim que me senti...\r\n@
716,717 Como é que é?!\c\nVocê nao gostou desta peca aqui?\n@?\c\nNeste momento, me sinto assim...\n@
718,719 Qual é a peca que você tem mais orgulho\nde usar hoje?
720,721 Olhe só, @...\nQue demais!\c\nNeste momento, me sinto assim...\n@
722,723 Adivinhe que peca tenho orgulho de usar.
724,725 ...\c\nAcertou!\c\nÉ esta aqui, @.\nDemais, né?\c\nNeste momento, me sinto assim...\n@
726,727 ...\c\nQue pena!\c\nA resposta nao é\n@!\c\nÉ @!\c\nNeste momento, me sinto assim...\n@
728,729 Quer saber meu segredo?
730,731 Meu segredo é...\n@\c\nEntendeu o que eu quis dizer?
732,733 ...\c\nTambém quero saber seu segredo.\c\nSe registrar seu segredo no seu perfil,\neu conto o meu.
734,735 Ah.\n@
''','story_text')
