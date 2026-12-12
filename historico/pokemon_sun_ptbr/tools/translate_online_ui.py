"""Contextual drafts for the original game's online battle UI, preserving legacy URLs."""
from workbench import apply, read, bank_path

entries={
0:'Batalha Livre',1:'Batalha por Pontos',2:'Competição Online',3:'Competição Amistosa',
4:'Batalha Individual',5:'Batalha em Dupla',6:'Batalha Real',7:'Batalha Especial',
8:'Continuar batalhando',9:'Trocar Equipe de Batalha',10:'Parar de batalhar',
11:'Participar de competição',12:'Batalhar',13:'Ver ID Digital de Jogador',14:'Cancelar participação',
15:'Competição anterior',16:'Informações da competição',17:'Sim',18:'Não',
19:'Pokémon especiais: permitidos',20:'Pokémon especiais: proibidos',21:'Ler um código QR',
22:'Batalha de Campeonato',23:'Ponto de Batalha',24:'Batalha por Pontos',25:'Batalha Livre',
26:'Individual',27:'Em Dupla',28:'Especial',29:'Batalha Real',30:'Competição Online',33:'Competição Amistosa',
34:r'Bem-vindo ao Ponto de Batalha!\n\nAqui você pode batalhar por conexão\ncom pessoas do mundo inteiro!\n\nVocê também pode participar de competições\nnas quais se inscreveu no Pokémon Global Link.',
35:r'Nas Batalhas Livres, sua Equipe de Batalha não pode\nter Pokémon nem itens segurados repetidos.\nQuanto aos Pokémon especiais, você pode escolher\nse eles serão permitidos ou não.',
36:r'Pokémon especiais não podem participar de Batalhas por Pontos.\nSua Equipe de Batalha não pode ter Pokémon\nnem itens segurados repetidos.\n\nAs regras das Batalhas Especiais e dos Campeonatos\nMundiais Pokémon mudam a cada temporada.',
37:r'Para participar de Competições Online, você precisa\nse inscrever no site do Pokémon Global Link.\n\nAcesse o site do Pokémon Global Link para saber\nmais sobre as competições em andamento e suas regras:\n[VAR COLOR(0002)]http://www.pokemon-gl.com/[VAR COLOR(0000)]',
38:r'Para participar de Competições Amistosas, você precisa\nse inscrever no site do Pokémon Global Link.\n\nAcesse o site do Pokémon Global Link para conhecer\nas Competições Amistosas disponíveis para você\ne suas regras:\n[VAR COLOR(0002)]http://www.pokemon-gl.com/[VAR COLOR(0000)]',
39:r'Acesse o site do Pokémon Global Link para saber\nmais sobre este regulamento:\n[VAR COLOR(0002)]http://www.pokemon-gl.com/[VAR COLOR(0000)]\n\nVocê também pode usar um leitor de códigos QR\npara ler o código e abrir a página com os detalhes.',
40:r'Você pode optar pelo envio automático dos seus Vídeos\nde Batalha após Batalhas por Pontos. Assim, os códigos\nde busca poderão ser publicados no Pokémon Global Link.\n\nVocê pode participar das Batalhas por Pontos mesmo\nsem autorizar o envio automático dos seus vídeos.',
41:r'Você registrará os Pokémon participantes\nantes da primeira batalha.',
43:'Pontuação:',45:'Nº de batalhas:',47:'Vitórias:',49:'Derrotas:',57:'Pontuação:',
62:'Nº [VAR NUM3(0000)]',63:'Adversário 1',64:'Adversário 2',65:'Adversário 3',
66:'Escolha um modo.',
67:r'Você participará de uma Batalha Livre!\nQual formato de batalha deseja?',
68:r'Você participará de uma Batalha por Pontos!\nQual formato de batalha deseja?',
69:r'Você autoriza o envio automático\ndos seus Vídeos de Batalha?',
70:r'Para participar de Batalhas por Pontos,\ninscreva-se no site do Pokémon Global Link:\r\n[VAR COLOR(0002)]http://www.pokemon-gl.com/[VAR COLOR(0000)]\c',
71:r'Comunicando...\nAguarde um momento.',72:r'Verificando seu cartão SD...\nNão desligue o console.',
73:r'O regulamento foi atualizado.\c',74:r'Os dados do regulamento estão corrompidos.\nTente novamente.\c',
75:r'Os dados corrompidos do regulamento\nforam restaurados.\c',
76:r'Não foi possível salvar o regulamento.\nO cartão SD está cheio.\c',
77:r'O servidor está em manutenção.\nTente novamente mais tarde.\c',78:r'A temporada terminou.\c',
79:r'Deseja registrar seu console\npara as Batalhas por Pontos?',80:'Registrando seu console...',
81:r'Este console foi registrado.\c\nSe participar de uma Batalha por Pontos com\noutro console, seus resultados serão zerados.\c',
82:r'Você está tentando participar\ncom outro console.\c\nSeus resultados anteriores serão zerados.\nTem certeza de que deseja zerá-los?',
83:r'Zerando os resultados e registrando\nseu console...',
84:r'Seus resultados foram zerados\ne o console foi registrado.\c',
85:r'Buscando um Treinador adversário...\nAguarde.',
86:r'Um Treinador adversário foi encontrado!\nA batalha começará em breve.',
87:r'Não foi encontrado um Treinador adversário.\nTente novamente mais tarde.\c',
88:r'Erro de comunicação.\nRecomece o processo.\c',
89:r'A atualização dos resultados\nlevará algum tempo.\c\nVocê também pode consultá-los\nno site do Pokémon Global Link.\c\nDeseja continuar batalhando?',
90:'Deseja continuar batalhando?',91:'Verificando a situação das competições...',
92:r'Para participar da competição, inscreva-se\nno site do Pokémon Global Link:\r\n[VAR COLOR(0002)]http://www.pokemon-gl.com/[VAR COLOR(0000)]\c',
93:r'No momento, não há competições\ndas quais você possa participar.\c',
94:r'A competição da qual você\nestava participando terminou.\c\nAcesse o site do Pokémon Global Link para\nsaber mais sobre as próximas competições:\r\n[VAR COLOR(0002)]http://www.pokemon-gl.com/[VAR COLOR(0000)]\c',
95:r'A competição da qual você\nestava participando terminou.\c\nSua Equipe de Batalha foi desbloqueada.\c\nAcesse o site do Pokémon Global Link para\nsaber mais sobre as próximas competições:\r\n[VAR COLOR(0002)]http://www.pokemon-gl.com/[VAR COLOR(0000)]\c',
96:r'Você não pode participar desta competição.\c',
97:r'Se cancelar sua participação na competição,\nvocê não poderá participar\r\ndela novamente.\c\nDeseja cancelar sua participação\nem [VAR 01AF(0000)]?',
98:r'Você não poderá participar de\n[VAR 01AF(0000)].\c\nTem certeza de que deseja cancelar\nsua participação?',
99:r'Sua participação foi cancelada e sua\nEquipe de Batalha foi desbloqueada.\c',
100:'Baixando o ID Digital de Jogador...',101:r'O ID Digital de Jogador foi baixado.\c',
102:r'Escolha uma Equipe de Batalha\npara participar da competição.',
103:r'A competição em que você se inscreveu ainda não começou.\c\nConfira as datas da competição\nno Pokémon Global Link:\r\n[VAR COLOR(0002)]http://www.pokemon-gl.com/[VAR COLOR(0000)]\c',
104:r'Você cancelou sua participação\nnesta competição.\c',
105:r'Sua Equipe de Batalha está bloqueada\ne a Sincronização de Jogo foi concluída.\c\nTudo pronto para você participar\nda competição.\c',
106:r'Este não é o console usado para\nse inscrever na competição.\c\nConfira qual console está usando.\c',
107:r'Não é possível batalhar agora.\c\nConfira quando você poderá batalhar\nno Pokémon Global Link:\r\n[VAR COLOR(0002)]http://www.pokemon-gl.com/[VAR COLOR(0000)]\c',
108:r'Você atingiu o número máximo\nde batalhas do dia.\c\nNão será possível batalhar mais hoje.\c',
109:'Competição atual',110:'Competição anterior',111:'Você cancelou sua participação.',
112:'Você não pode participar desta competição.',
113:r'A câmera será ativada para fotografar\num código QR.',114:'Você obteve o ID Digital de Jogador.',
115:'O que deseja fazer?',
116:r'Você não tem o ID Digital de Jogador da\ncompetição em que está participando.\c\nDeseja cancelar sua participação?',
117:r'Se estiver participando de uma competição,\nvocê não poderá voltar a participar dela.\c\nTem certeza de que deseja cancelar\nsua participação?',
118:r'Se cancelar sua participação na competição,\nvocê não poderá participar\r\ndela novamente.\c\nDeseja cancelar sua participação\ne desbloquear a Equipe de Batalha?',
119:r'A Equipe de Batalha anterior foi desbloqueada\npara você participar de uma nova\r\nCompetição Amistosa.\c',
}
apply('game_text',5,[{'id':i,'target':t} for i,t in entries.items()])
b=read(bank_path('game_text',5))
ids=[31,32,44,46,48,50,51,52,53,55,56,58,59,60,61]
apply('game_text',5,[{'id':i,'target':b['records'][i]['source'],'status':'preserved',
    'reason':'Campo da interface formado somente por variável ou símbolo; sem texto fixo traduzível.'} for i in ids])

b=read(bank_path('game_text',11))
updates=[]
for i in range(38):
    source=f'Box {i+1}' if i<32 else f'Team {i-31}'
    assert b['records'][i]['source']==source
    updates.append({'id':i,'source':source,'target':f'Caixa {i+1}' if i<32 else f'Equipe {i-31}',
        'reason':'Rótulo numerado de armazenamento/equipe, conferido individualmente contra o padrão original e índice.'})
apply('game_text',11,updates)
print('Battle Spot and numbered storage names drafted.')
