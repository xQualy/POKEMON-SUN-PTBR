from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_series import series
series(40,r'''0 Conexao sem fio local estabelecida|Conexao com a internet estabelecida|Aperte Y para sair|Batalhar|Trocar|Aperte Y para participar|Lista de bloqueio|Troca por conexao|GTS|Troca Surpresa|Batalha por conexao|Visitar o Ponto de Batalha|Baixar regras
16 Batalha Individual|Batalha em Dupla|Batalha Múltipla|Batalha Real|Aperte Y para adicionar|Sim|Nao|A comunicacao sem fio está desativada.
25 Aceitar|Quer sair da Praca Festival?|Saindo...\nAguarde.|@ convida você para uma\nBatalha Individual.|@ convida você para uma\nBatalha em Dupla.|@ convida você para uma\nBatalha Múltipla.|@ convida você para uma\nBatalha Real.|O que deseja fazer?
34 Escolha como procurar participantes.|Que batalha deseja disputar?|Se colocar alguém na lista de bloqueio,\nvocê deixará de receber mensagens dessa pessoa.\c\nQuer adicionar esta pessoa à sua lista\nde bloqueio?|Sua lista de bloqueio foi atualizada.\c|O Cartao SD está cheio. Nao foi possível incluir\na pessoa na sua lista de bloqueio.\c\nFeche o jogo e libere espaco no Cartao SD.|Solicitando uma Batalha Individual.|Solicitando uma Batalha em Dupla.|Solicitando uma Batalha Múltipla.|Solicitando uma Batalha Real.|Todos aceitaram!|@ aceitou!|@ recusou o pedido.\c|Procurando participantes...|Você recebeu um pedido de @!|Parar de procurar participantes\npara a batalha?|Quer cancelar seu pedido?|Você cancelou o pedido.|A conexao foi interrompida.\c
54 Encerrando a missao...\nAguarde.|A comunicacao sem fio está desativada.\c\nO processo será encerrado porque nao foi\npossível estabelecer comunicacao.\c
57 Aceitando...\nAguarde.|A conexao foi perdida.\c
63 Preparando...\nAguarde.|Solicitando uma Troca por conexao...|@ convida você para uma\nTroca por conexao.
71 “@” em andamento. Toque para participar.
73 A comunicacao sem fio está desativada.\n\nAtive a comunicacao sem fio.|Nao é possível fazer trocas por conexao nem\npelo GTS. Um erro de comunicacao ou uma\nqueda de energia interrompeu a última troca\npor conexao ou pelo GTS.\n\n@Aguarde um pouco e tente trocar de novo.@|Sua equipe precisa de pelo menos dois\nPokémon para fazer uma troca.\n\nPrepare seus Pokémon e inicie a troca.|Nao dá para retirar o Pokémon depositado no\nGTS. Sua equipe e suas Caixas estao cheias.\n\nLibere espaco em uma Caixa antes de iniciar\numa troca pelo GTS.|Você precisa de dois Pokémon para disputar\numa Batalha em Dupla.\n\nPrepare seus Pokémon e inicie uma\nBatalha em Dupla.|As configuracoes de Controle dos Pais impedem\na conexao com a internet.
93 Tempo restante
99 Deseja sair desta missao?
102 Tempo restante:|Pontos totais:|Pontos individuais:|Participantes:''')
