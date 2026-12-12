from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_series import series
series(43,r'''1 Lista de amigos
4 ・Visita em @/@/20@|・Posicao entre VIPs: nº @|・Posicao entre visitantes: nº @|・Em uma Troca por conexao...|・Em uma Batalha Individual...|・Em uma Batalha em Dupla...|・Em uma Batalha Múltipla...|Lista de visitantes|Lista VIP|Batalha Individual|Batalha em Dupla|Batalha Real|Missao|Organizar missao|Entrar em missao
20 Nível em Batalhas|Nível em Trocas|Nível em Bens Materiais|Nível em Cuidados|Nível em Esforco Diário|Nível da Praca|Nível em Diversos
28 Recordes de Batalhas|Recordes de Trocas|Recordes de Bens Materiais|Recordes de Cuidados|Recordes de Esforco Diário|Recordes da Praca Festival|Recordes Diversos
39 NOVO RECORDE!|Meta:|Tempo limite:|Moedas Festival possíveis:|Melhor pontuacao total:|Melhor pontuacao individual:|Pontos totais:|Pontos individuais:
52 @ a @
54 Troca por conexao|Posicoes deste VIP|Posicoes deste visitante|Questionários|Resultados dos participantes|Lista de bloqueio|Batalha Múltipla|・Em uma Batalha Real...
63 ・Fazendo compras...|・Conversando com alguém...|・Passeando na Praca Festival...|@・Aceito batalhas a qualquer hora!@|@・Aceito trocas a qualquer hora!@|@・Participo de missoes a qualquer hora!@|・Usando o GTS...|・Em uma Troca Surpresa...|・No Ponto de Batalha...|・Participando de uma missao...|・Em uma aventura...
75 ・Nível da Praca Festival: @|Nº|Batalhas por conexao|Batalhas no Ponto de Batalha|Batalhas na Árvore de Batalha|Batalhas com Pokémon selvagens|Defesas do título da Liga|Golpes supereficazes usados|Movimentos Z usados
85 Trocas por conexao|Trocas Surpresa|Trocas no GTS|Depósitos no GTS
93 Pokéfeijoes coletados|Colheitas de Frutas|Dinheiro gasto|Pontos de Batalha gastos|Pecas de roupa coletadas
101 Pokémon capturados|Ovos chocados|Carinhos em Pokémon|Pokéfeijoes dados|Apelidos dados|Montarias em Pokémon
109 Pontos de Exp. ganhos
111 Pokémon evoluídos|Pokémon derrotados|Treinadores enfrentados
117 Nível da Praca Festival|Missoes disputadas|Estabelecimentos recebidos|Visitantes atendidos|Moedas Festival gastas
125 Pokémon Brilhantes encontrados|Vitórias na Loteria ID|Aumentos de PP|Trocas de roupa|Leituras de código QR|Fotos tiradas
133 Atualizar|Confirmar|Ver informacoes|Remover da lista VIP|Cancelar|Sim|Nao|Selecionar|Participar|Informacoes|Voltar|Organizar|Desbloquear
146 Você precisa de dois Pokémon para disputar\numa Batalha em Dupla.\n\nPrepare pelo menos dois Pokémon e inicie\numa Batalha em Dupla.
148 Você precisa de pelo menos dois Pokémon\npara fazer uma troca.\n\nPrepare seus Pokémon e inicie a troca.
150 Já há muitas missoes na internet. Nao é\npossível organizar outra agora.\n\nEntre em uma missao em andamento.|Você nao tem Bilhetes Festival para\norganizar uma missao.\n\nEntre em uma missao em andamento.
153 As listas de jogadores mostram quem já\nvisitou sua Praca Festival.\n\nSao três listas. Há a de visitantes, a VIP\ne a de bloqueio.|Lista de visitantes\nVocê pode registrar até 50 jogadores que\nconheceu pelos recursos de comunicacao.\n\nQuando novos jogadores chegarem à sua Praca\nFestival, aqueles cujos dados estao há mais\ntempo sem atualizacao sairao da lista.|Lista VIP\nQuem entrar na sua lista VIP nao sairá dela\nautomaticamente.\n\nPara incluir alguém, fale com a pessoa na sua\nPraca Festival e escolha “Vou te cadastrar\ncomo VIP!”.|Você pode incluir até 50 jogadores na lista VIP.\n\nPara remover alguém, selecione o jogador e\nescolha “Remover da lista VIP”. A pessoa sairá\nda sua lista VIP.|Lista de bloqueio\nJogadores nesta lista nao aparecerao na sua\nPraca Festival.\n\nVocê também nao receberá pedidos de batalha\nou de troca dessas pessoas.|Você pode adicionar até 100 jogadores à lista\nde bloqueio.\n\nVocê pode incluí-los ao receber um pedido\nde batalha ou de troca deles.|@ nao pode se comunicar agora.\c|Dados atualizados!\c|Quer convidar @ para jogar\ncom você?
163 Os jogadores que nao puderam se comunicar\nforam removidos.\c\nConfira as listas de novo.\c
166 O que deseja fazer com @?|Quer remover @ da sua lista VIP?|@ saiu da sua lista VIP.\c|Ao remover alguém da lista de bloqueio, você\nvoltará a receber pedidos dessa pessoa.\c\nQuer remover esta pessoa da sua lista\nde bloqueio?|A pessoa saiu da sua lista de bloqueio.\c|Nao é possível se comunicar com este jogador\nagora.\c|Quer disputar uma Batalha Individual?|Quer disputar uma Batalha em Dupla?|Quer disputar uma Batalha Múltipla?|Quer disputar uma Batalha Real?|Quer fazer uma Troca por conexao?|Quer participar de uma missao?|O jogo será salvo.\nTudo bem?|Quer participar desta missao?|Quer usar um Bilhete Festival para organizar\nesta missao?|Quer salvar o jogo?|Salvando...\nAguarde.|Pontos totais: @    ★: @\nPontos individuais: @    ★: @\c|Preparando...\nAguarde.
187 Nao foi possível entrar na missao.\nTente de novo mais tarde.\c|Esta missao já está terminando. Nao é\npossível participar.\c\nEscolha outra missao.\c
190 Nao é possível estabelecer conexao porque a\ncomunicacao sem fio está desativada.\c\nAtive a comunicacao sem fio.\c|Você nao pode participar desta missao porque\nnao há locais para onde enviar as pessoas.\c|Nao é possível organizar uma nova missao.\nParticipe de outra missao.\c''')
