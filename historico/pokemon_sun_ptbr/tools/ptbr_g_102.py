from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_series import series
series(102,r'''0 Nome
2 Nº de ID
4 Pokédex de Alola
6 Reg.|Dinheiro|$@
11 Pontos de Batalha
13 Tempo de jogo
17 Início da aventura
19 Retrato
22 Treinador Pokémon\nOficial|Você deu o primeiro passo como Treinador Pokémon!\n
24 Testes de Melemele\nconcluídos|Com este carimbo, todos os Pokémon até o Nv. 35\nobedecem a todos os seus comandos.|Testes de Akala\nconcluídos|Com este carimbo, todos os Pokémon até o Nv. 50\nobedecem a todos os seus comandos.|Testes de Ula’ula\nconcluídos|Com este carimbo, todos os Pokémon até o Nv. 65\nobedecem a todos os seus comandos.|Testes de Poni\nconcluídos|Com este carimbo, todos os Pokémon até o Nv. 80\nobedecem a todos os seus comandos.
32 Desafio das ilhas\nconcluído|Com este carimbo, todos os Pokémon obedecem\na todos os seus comandos.
34 Pokédex de Melemele\ncompleta|Você registrou todos os Pokémon da Ilha\nde Melemele!\n|Pokédex de Akala\ncompleta|Você registrou todos os Pokémon da Ilha\nde Akala!\n|Pokédex de Ula’ula\ncompleta|Você registrou todos os Pokémon da Ilha\nde Ula’ula!\n|Pokédex de Poni\ncompleta|Você registrou todos os Pokémon da Ilha\nde Poni!\n|Pokédex de Alola\ncompleta|Você registrou todos os Pokémon da regiao\nde Alola!\n
44 50 vitórias seguidas\nem Individuais|Você venceu 50 Batalhas Individuais seguidas\nna Árvore de Batalha.|50 vitórias seguidas\nem Dupla|Você venceu 50 Batalhas em Dupla seguidas\nna Árvore de Batalha.|Pokévisor Pro|Você obteve a versao final do Pokévisor!|50 vitórias seguidas\nem Múltiplas|Você venceu 50 Batalhas Múltiplas seguidas\nna Árvore de Batalha.''')
