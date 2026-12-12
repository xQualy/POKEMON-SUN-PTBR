"""Entry-specific PT-BR drafts for battle menus and video functions."""
from workbench import apply, read, bank_path

def put(bank, entries):
    apply('game_text',bank,[{'id':i,'target':v} for i,v in entries.items()])

put(3,dict(enumerate([
'♪ “Treinador”','♪ “Pokémon selvagem”','♪ “Pokémon Totem”','♪ “Kahuna da ilha”',
'♪ “Meu amigo Hau”','♪ “Gladio”','♪ “Equipe Skull”','♪ “Comandante da Equipe Skull”',
'♪ “Chefe da Equipe Skull”','♪ “Fundação Aether”','♪ “Samina, versão 1”',
'♪ “Samina, versão 2”','♪ “Entram as Ultracriaturas”','♪ “Elite dos Quatro”',
'♪ “Defesa do título da Liga”','♪ “Pokémon lendário”','♪ “Batalha Real”',
'♪ “Divindade guardiã”','♪ “Chefe da Árvore de Batalha”','Música 20','Música 21'])))
put(6,{
0:'Confirmar',1:'Criar Equipe de Batalha',2:'Ver regras de batalha',3:'Sim',4:'Não',
5:'Ler um código QR',6:'Trocar',7:'Ver regras de batalha',8:'Escolher Equipe de Batalha',
15:'Ler um código QR',17:'Equipe',
18:r'\n[VAR COLOR(0001)]\n\n\n\nOvos de Pokémon não podem participar.[VAR COLOR(0000)]',
19:r'\n[VAR COLOR(0001)]\n\n\n\nVocê não tem Pokémon suficientes.[VAR COLOR(0000)]',
20:r'\n[VAR COLOR(0001)]\n\n\n\nVocê tem Pokémon demais para participar.[VAR COLOR(0000)]',
21:r'[VAR COLOR(0001)]\n\n\n\nFalta pelo menos um dos Pokémon\nexigidos para participar.[VAR COLOR(0000)]',
22:r'[VAR COLOR(0001)]\n\n\n\nPelo menos um dos Pokémon tem\num golpe proibido.[VAR COLOR(0000)]',
23:r'[VAR COLOR(0001)]\n\n\n\nPelo menos um dos Pokémon\nnão pode participar.[VAR COLOR(0000)]',
24:r'[VAR COLOR(0001)]\n\n\n\nPelo menos um dos Pokémon está\nsegurando um item proibido.[VAR COLOR(0000)]',
25:r'[VAR COLOR(0001)]\n\n\n\nPelo menos um dos Pokémon não\natende ao requisito de nível.[VAR COLOR(0000)]',
26:r'[VAR COLOR(0001)]\n\n\n\nDois ou mais dos seus Pokémon\nsão da mesma espécie.[VAR COLOR(0000)]',
27:r'[VAR COLOR(0001)]\n\n\n\nPelo menos dois dos Pokémon estão\nsegurando o mesmo item.[VAR COLOR(0000)]',
28:r'[VAR COLOR(0001)]\n\n\n\nA quantidade de Pokémon especiais\nque você tem excede o limite.[VAR COLOR(0000)]',
29:r'\n[VAR COLOR(0001)]\n\n\n\nEquipes de Batalha QR não podem participar.[VAR COLOR(0000)]',
30:r'[VAR COLOR(0001)]\n\n\n\nVocê não atende aos requisitos\npara participar.[VAR COLOR(0000)]',
31:r'Esta Equipe de Batalha está inscrita\nem uma Competição Presencial.\c\nEla está bloqueada e não pode ser usada.\c',
32:r'Esta Equipe de Batalha está inscrita\nem uma Competição Online.\c\nEla está bloqueada e não pode ser usada.\c',
33:r'Ao inscrever uma Equipe de Batalha em uma\ncompetição, ela ficará bloqueada até o fim.\c\nDurante o bloqueio, você não poderá substituir\nnem trocar os Pokémon ou mudar seus itens.\c\nDeseja mesmo inscrever\n[VAR 0122(0000)] nesta competição?',
34:'Escolha uma Equipe de Batalha.',
35:r'Você não tem uma Equipe de Batalha.\c\nCrie uma Equipe de Batalha.',
36:r'Você usará [VAR 0122(0000)] na batalha.\nTudo bem?',
37:r'Parece haver um problema com um ou mais\nPokémon da sua Equipe de Batalha.\c',
38:'Verificando a Equipe de Batalha...',
39:r'Esta Equipe de Batalha está inscrita\nem uma Competição Amistosa.\c\nEla está bloqueada e não pode ser usada.\c',
})
put(7,{1:'Equipe de [VAR TRNAME(0000)]',2:'Escolha um Treinador.',
       3:'Quer escolher este Treinador?',4:'Sim',5:'Não'})
put(8,{
0:'Gravador de Batalhas',
1:r'O Gravador de Batalhas permite gravar confrontos, como\nbatalhas por conexão e no Ponto de Batalha,\npara assistir depois.\n\nVocê também pode usar os dados gravados para\nrecriar a equipe adversária e batalhar\ncontra ela.',
2:r'Você pode publicar os Vídeos de Batalha gravados\nno seu Gravador de Batalhas e buscar e assistir\na vídeos publicados por outras pessoas.\nCada vídeo publicado recebe um código de busca.\nCompartilhe esse código para que outras pessoas\nassistam ao mesmo vídeo, mesmo de longe.',
3:'Batalha Inversa',5:'Reproduções:',6:'Registro:',13:'Nº [VAR NUM4(0000,002C)]',
14:'É preciso ter a atualização mais recente para assistir a este vídeo.',
15:'Turno:',16:'Vitória por nocaute',17:'Vitória por decisão ao fim do tempo',
18:'Vitória por desistência do adversário',19:'Empate por decisão',
20:'Jogador 2',21:'Jogador 3',22:'Jogador 4',
24:r'Não há Vídeos de Batalha.\n\nVocê pode gravar até 100 vídeos em batalhas\npor conexão, no Ponto de Batalha e outras.\n\nUse os vídeos para estudar as batalhas!',
25:'Batalha por conexão',26:'Ponto de Batalha',27:'Árvore de Batalha',28:'Domo da Batalha Real',
29:'Competição Online',30:'Competição Presencial',31:'Competição Amistosa',
32:'Abrir Gravador de Batalhas',33:'Buscar Vídeo de Batalha',34:'Publicar Vídeo de Batalha',
35:'Sim',36:'Não',37:'Excluir vários',38:'Excluir',39:'Trocar',40:'Voltar um turno',
41:'Pular um turno',42:'Sair',43:'Abra o Gravador de Batalhas!',44:'O que deseja fazer?',
45:r'Verificando o cartão SD...\nNão desligue o console.',46:r'Os Vídeos de Batalha corrompidos foram excluídos.\c',
47:r'Verificando o servidor...\nNão desligue o console.',
48:r'Seu Gravador de Batalhas se conectou\nà internet com sucesso.\c',
49:r'Os [VAR NUM3(0000)] Vídeos de Batalha selecionados\nserão excluídos. Tem certeza?',
50:r'Excluindo Vídeos de Batalha...\nNão desligue o console.',51:r'Exclusão concluída!\c',
52:r'Escolha uma Equipe de Batalha para\nusar em uma simulação.\c',
53:r'Se publicar este Vídeo de Batalha, você só\npoderá retirá-lo do acesso público amanhã.\c\nDeseja publicar este Vídeo de Batalha\nna internet?',
54:r'Não é possível publicar este Vídeo de Batalha.\c',
55:r'Enviando o Vídeo de Batalha...\nNão desligue o console.',
56:r'O Vídeo de Batalha foi publicado\nna internet.\c',
57:r'Deseja retirar este Vídeo de Batalha\ndo acesso público?',
58:r'Só será possível retirar este Vídeo de Batalha\ndo acesso público amanhã.\c',
59:r'O Vídeo de Batalha foi retirado\ndo acesso público.\c',
60:r'Este Vídeo de Batalha será excluído.\nTem certeza?',61:'Buscando o Vídeo de Batalha...',
62:r'O Vídeo de Batalha não foi encontrado.\c',
63:r'É preciso ter a atualização mais recente\npara assistir a este Vídeo de Batalha.',
64:r'Não é possível reproduzir este Vídeo de Batalha.\c',
65:r'Preparando o Vídeo de Batalha...\nAguarde.',
66:r'Escolha um adversário para a simulação.\c',
67:r'Retirando do acesso público...\nNão desligue o console.',
68:r'Avançando o vídeo...\nAguarde um momento.',69:r'Comunicando...\nAguarde.',
70:'Batalha Individual',71:'Batalha em Dupla',72:'Batalha Real',73:'Batalha Múltipla',
74:'Batalha por conexão',75:'Ponto de Batalha',76:'Árvore de Batalha',77:'Domo da Batalha Real',
79:'Batalha Livre',80:'Batalha por Pontos',81:'Batalha Especial',82:'Individual',83:'Em Dupla',
84:'Múltipla',85:'Super Individual',86:'Super em Dupla',87:'Super Múltipla',
88:'Classe Normal',89:'Classe Super',90:'Classe Hiper',91:'Classe Mestre',
93:'Derrota por nocaute',94:'Derrota por decisão ao fim do tempo',95:'Derrota por desistência',
96:'Primeiro lugar',97:'Segundo lugar',98:'Terceiro lugar',99:'Quarto lugar',100:'Batalha de Campeonato',
101:r'Não é possível publicar mais Vídeos de Batalha.\c\nVocê pode manter no máximo 10 Vídeos\nde Batalha publicados.\c\nRetire um vídeo do acesso público ou\nexclua um Vídeo de Batalha que\r\njá tenha sido publicado.\c',
})
put(9,{
0:r'Não é possível gravar vídeos com este Treinador.\c',
1:'Deseja salvar um vídeo desta batalha?',
2:r'Não será salvo um vídeo da última batalha.\nTudo bem?',
3:r'Não é possível salvar o vídeo.\nSeu cartão SD está cheio.\c',
4:r'Não há mais espaço para Vídeos de Batalha.\nNão foi possível salvar o último vídeo.\c\nAbra o Gravador de Batalhas e exclua\nvídeos antigos que não queira mais guardar.\c',
5:r'Salvando o vídeo...\nNão desligue o console.',
6:r'Atenção!\c\nNão há mais espaço para Vídeos de Batalha.\c\nVocê só poderá salvar novos vídeos\nse excluir alguns vídeos antigos.\c\nAbra o Gravador de Batalhas e exclua\nvídeos antigos que não queira mais guardar.\c',
7:r'Seu Vídeo de Batalha foi salvo!\c',8:r'Não foi possível salvar seu Vídeo de Batalha.\c',
9:r'Não é possível gravar esta batalha.\c',10:'Sim',11:'Não',
})
for bank,ids in {6:[9,10,11,12,13,14],7:[0],8:[4,8,9,10,11,12,23,78,92]}.items():
    b=read(bank_path('game_text',bank))
    apply('game_text',bank,[{'id':i,'source':b['records'][i]['source'],
        'target':b['records'][i]['source'],'status':'preserved',
        'reason':'Variáveis, símbolos ou formato numérico da interface sem palavras fixas traduzíveis.'} for i in ids])

put(33,{0:'Números'})
put(64,{0:'Digite um código de Vídeo de Batalha.',1:'Digite seu código ou senha.',38:'Voltar',39:'Confirmar'})
for bank,ids in {33:list(range(1,47)),64:list(range(2,38))+[40]}.items():
    b=read(bank_path('game_text',bank))
    apply('game_text',bank,[{'id':i,'source':b['records'][i]['source'],
         'target':b['records'][i]['source'],'status':'preserved',
         'reason':'Caractere individual do seletor alfabético/teclado do jogo; preservar o caractere e o índice originais.'} for i in ids])
print('Drafts saved for banks3,6,7,8,9,33,64.')
