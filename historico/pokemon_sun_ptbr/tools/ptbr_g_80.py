from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_series import series
series(80,r'''0 Pokédex:
3 Tempo de jogo:
8 Último salvamento
11 Quer salvar sua aventura até aqui?|Salvando sua aventura...\nNao desligue o console.|Jogo salvo.|Nao foi possível salvar o jogo.|Sim|Nao|Dados necessários para a conexao com a\ninternet obtidos.\c\nQuer salvar o jogo?\n''')
