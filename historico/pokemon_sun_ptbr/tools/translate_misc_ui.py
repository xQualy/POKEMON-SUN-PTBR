"""Entry-specific drafts for tutorial, transition, save and network UI."""
from workbench import apply,read,write,bank_path

def put(bank,values):
    current=read(bank_path('game_text',bank))
    apply('game_text',bank,[{'id':i,'source':current['records'][i]['source'],'target':t}
         for i,t in values.items() if current['records'][i]['status']=='pending'])

def preserve(bank,ids,reason):
    current=read(bank_path('game_text',bank))
    apply('game_text',bank,[{'id':i,'source':current['records'][i]['source'],
        'target':current['records'][i]['source'],'status':'preserved','reason':reason}
        for i in ids if current['records'][i]['status']=='pending'])

put(20,{1:r'Primeiro enfraqueca o Pokémon um pouco,\ndepois tente jogar uma Poké Bola nele!',
2:'Kukui usou uma Poké Bola!',3:r'Se ele estiver segurando um Normalium Z\ne você escolher um golpe do tipo Normal...',
4:'da pra usar o Poder Z! Olha so!'})
preserve(20,[0],'Nome proprio de personagem: Kukui.')
put(21,{1:'Nv.'})
preserve(21,[0,2],'Variavel de nome ou numero; sem palavra fixa traduzivel.')
put(22,{0:'No dia seguinte...',1:'Três meses depois...',2:'Algumas horas antes...',
10:r'A missao de conservacao das Ultracriaturas terminou!\nAlola brilha com toda sua beleza',
13:r'Apresentado por\nGAME FREAK',14:r'E assim terminou o desafio das ilhas\nde [VAR TRNAME(0000)].',
15:r'A festa para celebrar o primeiro titulo da Liga\nde Alola durou até tarde da noite...',
16:r'Foi tao divertido...\nQue bom ter conhecido vocês...',
17:r'Esses momentos em Alola...\nserao sempre minhas lembrancas mais preciosas...',18:'No dia seguinte...'})
preserve(22,[11,12],'Titulo proprio do jogo preservado: Pokémon Sun/Pokémon Moon.')
put(24,{0:'MENU',1:'CHAMADOR DE MONTARIA',2:'POKÉMON',3:'POKÉDEX',4:'BOLSA',
5:'PASSAPORTE DE TREINADOR',6:'SALVAR',7:'OPCOES',8:'CONEXAO RAPIDA',9:'PRACA FESTIVAL',
10:'VIDEO DE BATALHA',11:'LEITOR QR',12:'POKÉ PELAGO',13:'CUIDADOS POKÉMON',
15:'Para onde deseja mover este icone?'})
preserve(24,[14],'Variavel numerica sem texto fixo.')
put(25,{0:r'Para se conectar com outra pessoa,\nvocês dois devem manter o toque\nna tela inferior dos seus consoles.',
1:r'Buscando outro jogador...\nAguarde um momento.',2:'Encontramos [VAR TRNAME(0000)]!',
3:r'A comunicacao sem fio esta desativada.\n\nAtive a comunicacao sem fio.',
4:'Toque na tela inferior.',5:'Conectando...'})
put(26,{0:r'Você corre de volta ao Centro Pokémon, protegendo\nseus Pokémon exaustos de qualquer outro perigo...',
1:r'Você corre de volta para casa, protegendo\nseus Pokémon exaustos de qualquer outro perigo...'})
put(27,{
0:'Criar ID de Sincronizacao',1:'Informacoes',2:'Sincronizacao de Jogo',3:'O que é a Sincronizacao?',
4:'Preparar a Sincronizacao',5:'Como usar a Sincronizacao',6:'Sim',7:'Nao',8:'ID de Sincronizacao',
9:r'Para usar a Sincronizacao de Jogo, visite o site do Pokémon\nGlobal Link, administrado pela The Pokémon Company e suas\nafiliadas, e registre o ID de Sincronizacao exibido na tela.\n<Pokémon Global Link>\n[VAR BD00(0003,0000,0000)]http://www.pokemon-gl.com/[VAR BD01]\n',
11:r'<Registro de Sincronizacao>\nVocê sincronizou às [VAR BD00(0003,0000,0000)][VAR NUM2(0003)]:[VAR NUM2(0004)] em [VAR NUM2(0001)]/[VAR NUM2(0002)]/20[VAR NUM2(0000)] [VAR BD01].\nUm Presente Misterioso foi enviado\npelo Pokémon Global Link.\n<Pokémon Global Link>\n[VAR BD00(0003,0000,0000)]http://www.pokemon-gl.com/[VAR BD01]',
12:r'<Registro de Sincronizacao>\nVocê sincronizou às [VAR BD00(0003,0000,0000)][VAR NUM2(0003)]:[VAR NUM2(0004)] em [VAR NUM2(0001)]/[VAR NUM2(0002)]/20[VAR NUM2(0000)] [VAR BD01].\n\n<Pokémon Global Link>\n[VAR BD00(0003,0000,0000)]http://www.pokemon-gl.com/[VAR BD01]',
14:r'<O que é a Sincronizacao?>\n\nA Sincronizacao de Jogo conecta\nPokémon Sun ou Pokémon Moon\nao site do Pokémon Global Link:\n[VAR COLOR(0002)]http://www.pokemon-gl.com/[VAR COLOR(0000)].',
15:r'<O que é a Sincronizacao?>\n\nA Sincronizacao envia automaticamente seus\ndados salvos ao site do Pokémon Global Link,\nonde você pode ver seu progresso no jogo.',
16:r'<O que é a Sincronizacao?>\n\nVincule seu jogo ao site do Pokémon Global Link\npara participar de Batalhas por Pontos e\ncompeticoes, além de alugar Equipes de Batalha.',
17:r'<Preparar a Sincronizacao>\n\nPara usar a Sincronizacao de Jogo,\nsiga estas etapas.\n\n1. Crie seu ID de Sincronizacao.\n2. Registre o ID no\nPokémon Global Link.',
18:r'<Preparar a Sincronizacao>\n1. Criar seu ID de Sincronizacao\n\nEscolha “Criar ID de Sincronizacao”\nna tela inicial da Sincronizacao de Jogo\npara criar seu ID.',
19:r'<Preparar a Sincronizacao>\n2. Registrar o ID de Sincronizacao no\nPokémon Global Link\n\nVisite o site do Pokémon Global Link:\n[VAR COLOR(0002)]http://www.pokemon-gl.com/[VAR COLOR(0000)].\nRegistre seu ID de Sincronizacao no site\npara poder usar a Sincronizacao de Jogo.',
20:r'<Preparar a Sincronizacao>\n\nPara registrar seu ID de Sincronizacao,\ncrie uma conta do Pokémon Global Link\nno site do servico, administrado pela\nThe Pokémon Company e suas afiliadas.\nPara saber mais, visite o site\ndo Pokémon Global Link:\n[VAR COLOR(0002)]http://www.pokemon-gl.com/[VAR COLOR(0000)]',
21:r'<Como usar a Sincronizacao>\n\nEscolha “Sincronizacao de Jogo” para\nse conectar ao Pokémon Global Link.\nVocê so podera se conectar ao site\npara jogar depois de registrar seu\nID de Sincronizacao no Pokémon Global Link.',
22:r'<Como usar a Sincronizacao>\n\nA Sincronizacao pode ocorrer automaticamente\nquando você se conecta à internet.',
23:r'<Como usar a Sincronizacao>\n\nVincule o jogo ao Pokémon Global Link para\nparticipar de Batalhas por Pontos no Ponto\nde Batalha e de varias competicoes. Você\ntambém podera organizar Competicoes Amistosas.',
24:r'<Como usar a Sincronizacao>\n\nAo vincular o jogo ao Pokémon Global Link,\nvocê também pode criar e publicar um codigo QR\nda Equipe de Batalha que usou em um confronto,\nou alugar Equipes de Batalha QR de outras pessoas.',
25:r'Boas-vindas à Sincronizacao de Jogo!\c\nEste recurso conecta seu jogo em\nPokémon Sun ou Pokémon Moon ao\r\nsite do Pokémon Global Link, administrado\r\npela The Pokémon Company e suas afiliadas.\c\nRegistre no site do Pokémon Global Link\no ID de Sincronizacao obtido em\r\nPokémon Sun ou Pokémon Moon. Seus dados\r\nsalvos serao enviados automaticamente e\r\nvocê podera aproveitar varios recursos do site.\c\nPara saber mais, escolha Informacoes\nna tela inicial da Sincronizacao de Jogo.\c',
26:r'A Sincronizacao falhou porque o ID nao\nesta registrado no Pokémon Global Link.\c\nVisite o Pokémon Global Link\ne informe seu ID de Sincronizacao.\c',
27:r'Boas-vindas à Sincronizacao de Jogo!\nO que deseja fazer?',
28:r'Deseja criar um ID para usar\na Sincronizacao de Jogo?',
29:r'Conectando ao servidor...\nAguarde.',30:r'Sincronizando o jogo...\nNao desligue o console.',
31:r'A criacao do ID de Sincronizacao foi\ncancelada. O servidor esta ocupado.\c\nAguarde e tente novamente mais tarde.\c',
32:r'Salvando...\nNao desligue o console.',
33:r'Seu ID de Sincronizacao foi criado.\c\nAgora você pode registra-lo\nno site do Pokémon Global Link.\c\nDepois disso, seus dados salvos serao\nenviados automaticamente ao site.\c\nPara saber como usar a Sincronizacao,\nleia “Informacoes”.\c',
34:r'A Sincronizacao foi cancelada. É preciso\nesperar mais antes de usa-la novamente.\c\nAguarde um pouco antes de tentar outra vez.\c',
35:r'Sincronizacao concluida!\c',36:r'Escolha o assunto sobre o qual\ndeseja saber mais.'})
preserve(27,[13],'Variavel de identificador tecnico, sem texto fixo.')
put(28,{
0:'TEMPO DA PARTIDA',1:'SEU TEMPO ',2:'TEMPO DO TURNO',3:'BOLSA',4:'LUTAR',5:'POKÉMON',6:'FUGIR',
7:'Supereficaz',8:'Pouco eficaz',9:'Sem efeito',10:'Eficaz',11:'MEGAEVOLUCAO',12:'PODER Z',
13:'EMPATE',14:'DERROTA',15:'VITORIA',17:'BATALHA REAL',27:'Velocidade',28:'PS',29:'Ataque',30:'Defesa',
31:'Atq. Esp.',32:'Def. Esp.',33:'FORA DE COMBATE',34:'POKÉRUS',35:'PARALISIA',36:'DORMINDO',
37:'CONGELADO',38:'QUEIMADURA',39:'ENVENENADO',40:'ENVENENADO',
41:'NORMAL',42:'LUTADOR',43:'VOADOR',44:'VENENOSO',45:'TERRESTRE',46:'PEDRA',47:'INSETO',48:'FANTASMA',
49:'ACO',50:'FOGO',51:'AGUA',52:'PLANTA',53:'ELÉTRICO',54:'PSIQUICO',55:'GELO',56:'DRAGAO',57:'SOMBRIO',58:'FADA',
64:'FIM',65:'MAIUSC.',66:'minusc.',67:'Simb.',68:'APERTE START',69:'APERTE START',70:'NOVO',
80:'POKÉDEX',81:'REGISTRADO!',82:'Ilha Melemele',83:'Ilha Ula’ula',84:'Ilha Poni',85:'Paraiso Aether',86:'Ilha Akala',
87:'Ultrafenda',88:'Prova concluida!',89:'Grande prova',90:'Concluida!',91:r'APRESENTADO POR\nGAME FREAK',92:'Nv.',
94:r'Parabéns!\nVocê conquistou o primeiro titulo da Liga de Alola!',
95:r'Parabéns!\nVocê conquistou o primeiro titulo da Liga de Alola!',
96:r'Parabéns!\nVocê defendeu seu titulo!',97:'VITORIA',98:'DERROTA',99:'EMPATE',132:'Inicio da prova'})
preserve(28,[16,18,19,20,21,22,23,24,25,26,59,60,61,62,63,71,72,73,74,75,76,77,78,79,93],
         'Sigla de idioma/VS, numero de versao ou simbolo. Preservar identificacao original, sem mudar idioma efetivo do Pokémon.')
put(30,{0:'Sessao de fotos',1:'Tirar foto',
2:r'Botao Y:\n  Aproximar / Afastar\n\nBotao L / Direita:\n  Girar à esquerda / à direita\n\nCima/Baixo:\n　Mover a câmera para cima ou para baixo com zoom',
3:r'Botao Y / Botao X:\n  Aproximar / Afastar\n\nBotao L / Botao R:\n  Girar à esquerda / à direita\n\nCima/Baixo/Esquerda/Direita:\n  Mover a câmera',
4:'Deseja salvar a foto que tirou?',5:'Sim',6:'Nao',7:'A foto foi salva!'})
preserve(31,[0],'Marcador de valor ausente, composto somente por tracos.')
preserve(32,[0,1],'Variavel numerica e separador sem texto fixo.')
preserve(32,[2,3,4,5],'Texto japonês literal ダミーメッセージ significa mensagem ficticia/de teste; marcador de desenvolvimento repetido, preservado sem inventar texto de jogador.')
put(34,{1:'Calma ai. So um segundinho...',2:r'Entao chegou o grande dia!\nVocê esta de mudanca pra Alola!',
3:'Alola é uma regiao formada por varias ilhas.',
4:r'Talvez seja por isso que a regiao esta cheia\nde Pokémon raros, né?',
5:r'Bom, preciso saber umas coisas sobre você\npra poder apresentar você ao pessoal!',
6:r'Qual foto eu uso no seu\nPassaporte de Treinador?',7:'É essa foto mesmo que você quer, né?',
8:r'Beleza! Agora escreva seu nome\npra mim.',9:'Entao seu nome é [VAR TRNAME(0000)]?',
10:r'Entendido, parceiro! Vou avisar todo mundo\npor aqui que você esta chegando!',
12:r'É um nome que acerta a gente como\num Raio vindo do céu! Uau!',
13:'Mal posso esperar pra conhecer você pessoalmente!',
14:r'[VAR TRNAME(0000)]!\nVenha me ajudar com estas caixas!',15:'Sim',16:'Nao',
17:'E Pokémon legais é o que nao falta aqui em Alola! ',18:'Que criaturas misteriosas!',
19:r'Eles estao por toda parte.\nNa grama, nas cavernas, no céu e no mar...',
20:r'Aqui em Alola, a gente adora os Pokémon\ne também conta muito com eles.',
21:r'Alguns de nos até batalham com eles!\nSao os Treinadores de Pokémon!',
22:'Opa! Boa tarde!',23:'Opa! Boa noite!',24:r'Rockruff! Da pra esperar eu terminar\nde falar pra gente brincar?!'})
preserve(34,[11],'Exclamacao contendo apenas o nome dinamico do jogador; preservar.')
print('Misc UI translations persisted; ambiguous UB test subtitles and move terms await decisions.')
