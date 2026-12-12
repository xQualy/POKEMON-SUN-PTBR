from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
for part in r'''103
38 Atravessou o espaco e o tempo para chegar\naté você. Veio de @@@.
39 Parece ter atravessado o espaco e o tempo\npara chegar até você. Veio de\n@@@.
40 Um encontro do destino o levou a atravessar\no espaco e o tempo para chegar até você.\nVeio de @@@.
41 Parece que um encontro do destino o trouxe\natravés do espaco e do tempo até você.@ @Veio de\n@@@.
42 Atravessou o espaco e o tempo para chegar\naté você. Veio de @@@ nos\nbons tempos de antigamente.
43 Parece ter atravessado o espaco e o tempo\npara chegar até você. Veio de\n@@@ nos bons tempos\nde antigamente.
44 Um encontro do destino o levou a atravessar\no espaco e o tempo até você. Veio de\n@@@ nos bons tempos\nde antigamente.
45 Parece que um encontro do destino o trouxe\natravés do espaco e do tempo até você.@ @Veio de\n@@@ nos bons tempos\nde antigamente.
80 Um misterioso Ovo Pokémon recebido\nde @@\n@em @/@/20@
81 Um misterioso Ovo Pokémon obtido\nde @@\n@em @/@/20@.
82 Um Ovo Pokémon muito misterioso obtido\nde @@\n@em @/@/20@.
83 Um Ovo Pokémon muito misterioso obtido\nde @@\n@em @/@/20@.
84 Um misterioso Ovo Pokémon obtido\nde @@\n@em @/@/20@.
85 “De olho no Ovo”\nDá para ouvir sons lá de dentro!\nEste Ovo vai chocar em breve!
86 “De olho no Ovo”\nParece que se mexe de vez em quando.\nTalvez esteja perto de chocar.
87 “De olho no Ovo”\nQue Pokémon vai sair deste Ovo?\nNao parece estar perto de chocar.
88 “De olho no Ovo”\nParece que ainda vai demorar bastante\npara este Ovo chocar.'''.strip().split('\n#'):
    n,v=part.split('\n',1)
    entries(int(n),v,'game_text')
