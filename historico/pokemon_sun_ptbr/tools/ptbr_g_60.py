from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_series import series
series(60,r'''0 Comunicando. Aguarde...|Escolha quem vai definir as regras.|Será escolhido quem define as regras da batalha.\c|Será escolhido quem define as regras da batalha.\c\nEm Batalhas Múltiplas, as equipes também\nserao definidas.\c|Será escolhido quem define as regras.\nAguarde.|Escolha as regras da batalha.\c|Enviando regras...\nAguarde.|As regras enviadas estao corrompidas.\c\nEscolha as regras de novo.\c|Há um problema com as regras enviadas.\nEscolha as regras de novo.\c|Há um problema com as regras recebidas.\nAs regras serao escolhidas de novo.\c|As regras recebidas estao corrompidas.\c\nAs regras serao escolhidas de novo.\c|Alguém nao pode participar da batalha.\nAs regras serao escolhidas de novo.\c|As regras da batalha serao escolhidas de novo.\c|Esperando pelos demais jogadores...\nAguarde.
15 Defina as equipes.\c|Definindo as equipes...\nAguarde.|Quem ficará na posicao @?|Escolha os Pokémon que vao participar.|Quer continuar jogando?|Você decidiu sair.|Esperando pelos demais jogadores...|A próxima batalha terá regras diferentes.|Alguém decidiu sair.\c
25 A próxima batalha terá as mesmas regras.|Prefere outras regras de batalha?|Avisando que você nao participará da batalha\ncom as regras escolhidas...
29 Deseja cancelar a batalha?|Encerrando a comunicacao...|A batalha vai terminar porque alguém encerrou\na comunicacao.\c|Se nao puder disputar a batalha com as regras\natuais, selecione\r\n“Nao posso participar”.\c|Quer definir as regras da batalha?|Quer deixar outro jogador definir as regras?|@ está definindo as regras\nda batalha.|@ desistiu de definir as regras.|Escolha uma equipe e inicie a batalha.
39 Há um problema com a Equipe de Batalha\nque você escolheu.|Confira e escolha os Pokémon de novo.|Sem os dados adicionais mais recentes, nao é\npossível enfrentar a Equipe de Batalha\r\ndo outro jogador.\c\nO outro jogador vai escolher os Pokémon\nde novo.\c|Há um problema com a Equipe de Batalha\ndo outro jogador.|Eu decido|Outro jogador decide|Jogar com outras regras|Jogar com as mesmas regras
50 Que comece a batalha!|Equipe participante
53 Nao posso participar|@Sem selecao@|Equipe A1|Equipe A2|Equipe B1|Equipe B2
61 Confirmar equipes|Sim|Nao
65 Automático|Voltar|Escolher de novo|Confirmar
70 Escolhendo...|Pronto!
74 =Dígito original da posicao.|=Dígito original da posicao.|=Dígito original da posicao.|=Dígito original da posicao.
81 Batalha Individual|Batalha em Dupla|Batalha Múltipla|Batalha Real|Regras Normais|Regras Ajustadas|Sem restricoes
107 Música 20|Música 21''')
