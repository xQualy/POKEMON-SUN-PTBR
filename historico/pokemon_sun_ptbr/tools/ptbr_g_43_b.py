from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
for part in r'''43
147 O console foi desligado durante a última troca\nou ao usar o GTS. Você ficará um tempo sem\npoder fazer trocas.\n\nAguarde cerca de @ minuto@{|s} antes de\ntentar trocar de novo.
152 Ainda nao se passaram 30 minutos desde a\núltima missao que você organizou.\n\nAguarde cerca de @ minuto@{|s}.
185 Você ganhou @ @{Moeda Festival|Moedas Festival} por\nconseguir um total de @ estrela@{|s}.\c\nParabéns!\c
186 Você nao ganhou Moedas Festival porque\nsó conseguiu @ estrela@{|s} no total.\c\nQue pena!\c'''.strip().split('\n#'):
    n,v=part.split('\n',1)
    entries(int(n),v,'game_text')
