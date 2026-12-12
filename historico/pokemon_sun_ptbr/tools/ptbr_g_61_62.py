from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
for part in r'''61
0 Salvando...\nAguarde.
1 @Atencao!\n\n@Se ocorrer um erro de comunicacao ou se\n@o console desligar durante a troca, você\n@ficará um tempo sem poder trocar Pokémon.
2 Comunicando. Aguarde...
3 Deseja parar de fazer trocas?
4 Sim
5 Nao
6 A outra pessoa decidiu parar de fazer trocas.\nA troca será encerrada.\c
#62
0 Será estabelecida uma conexao com a internet.\nDeseja continuar?
1 Conectando à internet...\nAguarde.
2,10 Encerrando a comunicacao.\nAguarde.
3,11 O modo de comunicacao mudou para\ncomunicacao sem fio local.\c
4 Agora você vai se conectar à internet.\nO jogo será salvo. Tudo bem?
5 Conectando.\nAguarde...
6 Conexao com a internet estabelecida.\c
7 Desconectando da internet...
8 O modo de comunicacao mudou para internet.\c
9 Deseja se desconectar da internet?
12 Conectando ao Pokémon Global Link.\nAguarde...
13 Falha no Game Sync. Seu ID do Game Sync\nnao foi registrado no Pokémon Global Link.\c\nAcesse o site do Pokémon Global Link\ne informe seu ID do Game Sync.\c
14 O servidor está ocupado.\nEncerrando o Game Sync...
15 Game Sync cancelado. É preciso esperar\nmais tempo para usá-lo de novo.\c\nAguarde um pouco antes de tentar usar\no Game Sync novamente.\c
16 O jogo será salvo.\nTudo bem?
17 Salvando...\nAguarde.
18 Game Sync em andamento...\nNao desligue o console.
19 Sim
20 Nao
21 Há uma missao global em andamento!\n\nPara se inscrever, entre no castelo e fale\ncom a recepcionista de missoes globais.
22 Conectando ao servidor...\nAguarde.
23 Falha no Game Sync.\c
24 Verificando os dados...\nAguarde.
25 As configuracoes de Controle dos Pais impedem\na conexao com a internet.\c'''.strip().split('\n#'):
    n,v=part.split('\n',1)
    entries(int(n),v,'game_text')
