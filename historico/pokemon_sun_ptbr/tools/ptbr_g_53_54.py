from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
for part in r'''53
0 O Cartao SD está cheio.\nNao é possível baixar dados.
1 Nenhum dado encontrado no servidor.\nTente de novo mais tarde.
2,5 A comunicacao com o servidor\nfoi interrompida.
3 Um erro encerrou a comunicacao.
4 A comunicacao com o outro Treinador\nfoi interrompida.
6 Falha na comunicacao.
7 Falha na conexao com o outro\nTreinador. Tente de novo desde\no início.
8 O sensor infravermelho pode estar\ncom defeito. Tente de novo desde o\ninício. Se o problema persistir,\ncontate o servico de atendimento\nao consumidor da Nintendo.
9 Falha na conexao por infravermelho.\nEscolha a mesma opcao de jogo que\na outra pessoa.
43 Nao foi possível reconhecer o Cartao SD.\n\nAperte o Botao POWER e insira\no Cartao SD de novo.
44 Ocorreu um erro de comunicacao.\n\nAperte o Botao POWER e encerre\no jogo.
#54
0 Troca Surpresa
6 Tempo restante
12 =Letra isolada da interface de troca.
13 Iniciar
14 Salvar
15 Deseja iniciar uma Troca Surpresa?
16 Procurando alguém para trocar...\nAguarde um momento.
17 Parece haver um problema com o Pokémon.\c
18 Nao encontramos ninguém para trocar...\c\nAguarde um pouco e tente de novo!\c
19 Encontramos alguém para trocar!\nA troca vai comecar.
20 Salve o jogo antes de iniciar uma\nTroca Surpresa.
21 Salvando...\nNao desligue o console.
22 Jogo salvo!\c
23 Pela internet, você pode trocar Pokémon com\ngente do mundo inteiro de forma rápida e fácil!\n\nEscolha um Pokémon para oferecer e o sistema\nvai procurar alguém para fazer a troca!
24 Falha na conexao com o outro jogador.\c'''.strip().split('\n#'):
    n,v=part.split('\n',1)
    entries(int(n),v,'game_text')
