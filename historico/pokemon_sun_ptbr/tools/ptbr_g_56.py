from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
for part in r'''56
0 Nao há mais espaco para presentes.\c\nAbra o Álbum de Cartoes e descarte alguns\nCartoes Maravilha antigos.\c\nRetire os presentes pendentes com o\nentregador em qualquer Centro Pokémon.\c
1 Você pode receber mais @ presente@{|s}.\nPara receber outros, retire seus presentes\r\ncom o entregador em qualquer Centro Pokémon.\c
2 Escolha como deseja receber o presente.
3 A comunicacao por infravermelho será iniciada.\c\nAponte seu Nintendo 3DS para o outro console\ne aperte o Botao A.
4 Procurando presentes...\nProgresso: @/100
5 Houve um problema ao receber o presente.\c
7 Atencao!\c\nSe a bateria acabar ou a conexao cair durante\no recebimento de um presente por código ou\r\nsenha, você nao poderá usar o mesmo código\r\nou senha para receber o presente de novo.\c\nVerifique a carga da bateria do console.\nConfira também se nao há problemas\r\nde comunicacao.\c\nDeseja receber um presente por código\nou senha?
8 Será estabelecida uma conexao com a internet.\nDeseja continuar?
9 Conectando à internet...\nAguarde.
10 Como o código ou a senha estava incorreto,\nvocê terá que esperar um pouco antes de\r\ndigitar o código de novo.\c\nTente de novo mais tarde.\c
11 Digite o código ou a senha.\c
12 Verificando...\nNao desligue o console.
13 Código ou senha incorretos.\nConfira o código.\c
14 Deseja digitar o código ou a senha de novo?
15 O presente nao foi encontrado...\c
16 Você já recebeu este presente e nao pode\nreceber outro igual.\c
17 Deseja desistir de receber este presente?
18 Recebendo seu presente...\nNao desligue o console.
19 Você pode receber este presente uma vez por dia.\c\nComo já recebeu o de hoje, só poderá receber\noutro amanha.\c
25 Você pode receber este presente uma vez por dia.\c\nDepois de recebê-lo, só poderá receber outro\nno dia seguinte.\c
26 Presente recebido.\nAperte o Botao A.\c
27 O que deseja fazer com este Cartao Maravilha?
28,36 Deseja descartar este cartao?
29 Nao é possível descartar este cartao porque\nvocê ainda nao retirou o presente.\c
30 Escolha um cartao para trocar de lugar.
31 Salvando seu Álbum de Cartoes...\nNao desligue o console.
32 Nao há mais espaco para presentes.\c\nInicie o jogo e retire seus presentes com\no entregador em qualquer Centro Pokémon.\c
33 Nao há mais espaco para Cartoes Maravilha.\c\nPara aceitar outro presente, descarte pelo\nmenos um Cartao Maravilha.
34 Descarte um cartao que nao queira mais\nguardar.\c
35 Você precisa descartar um cartao para\nreceber um presente. Tudo bem?
37 Escolha o assunto sobre o qual deseja saber.
38 Nao há presentes disponíveis no momento.\c\nAperte o Botao B ou selecione Voltar para\nencerrar a comunicacao.\c
39 A comunicacao será encerrada porque nao há\nmais presentes para receber.\c
40 Você pode receber no máximo 10 presentes\npor dia.\c\nComo já recebeu 10 presentes hoje, você\natingiu o limite diário.\c\nAmanha poderá receber presentes de novo.\c
41 A comunicacao sem fio está desativada.\nAtive a comunicacao sem fio.\c
42 Há uma atualizacao disponível para este programa.\c\nÉ preciso instalar a atualizacao para se\nconectar à internet.\c\nDeseja fechar o programa e acessar a\nNintendo eShop para baixar a atualizacao?
43 Encerrando porque nao foi possível conectar\nà internet.\c
45 Cartao descartado.\c
46 Ainda há pelo menos um presente que você\npode receber. Deseja sair?
47 Código ou senha incorretos.\nConfira o código ou a senha.\c
48 Seu jogo nao pode receber o presente\ndeste código ou senha.\c
49 Seu jogo nao pode receber o presente\ndeste código ou senha.\c
50 Este código já foi usado.\c\nDepois de usado, um código também nao pode\nser usado em outro jogo.\c
51 Você já recebeu o presente deste código\nou senha.\c
52 Este código foi usado em outro jogo.\c
53 Você ainda nao pode receber o presente\ndeste código ou senha.\c
54 O código ou a senha expirou.\nVocê nao pode receber o presente.\c
55 Falha ao atualizar o código ou a senha...\c\nVocê nao pode receber o presente deste\ncódigo ou senha.\c
56,105 Receber presente
57 Ver Álbum de Cartoes
58 Ler informacoes
59 Sim
60 Nao
61 Ver verso
62 Ver frente
63 Descartar
64 Trocar de lugar
65,103 Sobre o Álbum de Cartoes
66,104 Quando o álbum está cheio
67 Sobre o Presente Misterioso
68 Por rede sem fio local
69 Pela internet
70 Por infravermelho
71 Com código ou senha
73 Voltar
76 Informacoes
77 Escolha o assunto sobre o qual deseja saber.
81 Botao A: Concluir
82 Cartao Maravilha
83 Data de recebimento
84 @/@/20@
88 Distribuindo o presente...@“@”@
89 Entregue\n・@ × @
90 Entregue\n・@ Nv. @
91 Entregue\n・@ PB
92 Entregue\n・@ × @\n・@ × @
93 Entregue\n・@ × @\n・@ × @\n・@ × @
94 Entregue\n・@ × @\n・@ × @\n・@ × @\n・@ × @
95 Entregue\n・@ × @\n・@ × @\n・@ × @\n・@ × @\n・@ × @
96 Entregue\n・@ × @\n・@ × @\n・@ × @\n・@ × @\n・@ × @\n・@ × @
97 @Aviso: você já recebeu este presente.@
98 @Aviso: você já atingiu o limite de presentes de hoje.@
99 Entregue\n・Um Ovo Pokémon
100 Álbum de Cartoes
101 Entregue\n・@ Nv. @\n・@@
102 Sobre os Presentes Misteriosos
106 Escolha como deseja receber seu presente.
107 Um presente do PGL
108 Boas-vindas ao Presente Misterioso!\n\nCom o Presente Misterioso, você pode receber\nótimos presentes por vários modos de comunicacao.\n\nDepois de receber um presente, retire-o com\no entregador em qualquer Centro Pokémon.
109 Quando você recebe um Presente Misterioso,\no Cartao Maravilha correspondente aparece\nno Álbum de Cartoes.\n\nAo retirar o presente com o entregador,\no cartao recebe um carimbo.\n\nLembre-se de retirar os presentes dos cartoes\nque ainda estao sem carimbo.
110,111 Você pode guardar até 48 cartoes no álbum.\n\nQuando nao houver mais espaco, você nao poderá\nreceber novos cartoes. Descarte alguns cartoes\ndo álbum.
112 Se nao conseguir receber presentes, confira\no Álbum de Cartoes.\n\nSe ele já tiver 48 Cartoes Maravilha, escolha\no cartao de um presente que já retirou e aperte\no Botao A para descartá-lo.
113,114 Se houver presentes à sua espera, retire-os\ncom o entregador em qualquer Centro Pokémon.
115 Com o Presente Misterioso, você pode receber\nótimos presentes por vários modos de comunicacao.\n\nDepois de receber um presente, retire-o com\no entregador em qualquer Centro Pokémon.
116 Há várias maneiras de receber presentes.\n\nEscolha um método de acordo com as instrucoes\ndo presente que deseja receber.\n- Rede sem fio local\n- Internet\n- Infravermelho\n- Código ou senha
117 Você ainda nao recebeu presentes.\c
118 Entregue\n・Pokéfeijao Arco-Íris × @
119 Encerrando a comunicacao...\nAguarde.
120 Nao é possível usar a Nintendo eShop.\c
121 Todos os Cartoes Maravilha foram apagados\ndo seu Álbum de Cartoes.\c
122 Um presente foi encontrado, mas você nao pode\nrecebê-lo com o programa atual.\c'''.strip().split('\n#'):
    n,v=part.split('\n',1)
    entries(int(n),v,'game_text')
