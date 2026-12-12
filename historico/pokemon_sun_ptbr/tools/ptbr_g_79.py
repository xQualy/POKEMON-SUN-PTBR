from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_series import series
series(79,r'''0 Verificando o Cartao SD...\nNao desligue o console.|As regras de batalha salvas no Cartao SD\c\nestavam corrompidas.\nAs regras corrompidas foram apagadas.\c|Procurando dados...\nAguarde.
4 Dados nao encontrados.\c|Deseja parar a busca por dados?|O que deseja fazer com\n@?|Você já baixou estes dados.\c|Salvando dados no Cartao SD...\nNao desligue o console.|Gravacao de @\nno Cartao SD concluída.\c|Há regras de batalha demais.\nDeseja apagar alguns dados?|Escolha os dados que deseja apagar.\c|Mudou de ideia sobre apagar os dados?|Deseja mesmo apagar\n@?|Apagando dados...\nNao desligue o console.|Os dados de @\nforam apagados do Cartao SD.\c\nEscolha as regras de batalha que quer adicionar.\c|Deseja selecionar\n@?|Deseja cancelar a escolha das regras?|Pelo menos uma pessoa nao pode jogar com\nestas regras de batalha.\c\nEscolha outro conjunto de regras.\c|Nao há espaco livre suficiente no Cartao SD.\c\nFeche este programa e desligue o console.\nDepois, confira o conteúdo do Cartao SD\r\npara liberar espaco.\c|Nao há espaco no Cartao SD para salvar\nmais regras.\c\nDeseja apagar regras de batalha salvas\nno Cartao SD?
22 Sim|Nao|Baixar|Informacoes|Voltar|Apagar|Confirmar
30 Sem restricoes
32 @ ou mais|@ a @|Todos no Nv. @|Até @|Permitido|Proibido
40 Nº de Pokémon:|Nível dos Pokémon:|Pokémon especiais:|Pokémon iguais:|Itens iguais:|Batalha Individual|Batalha em Dupla|Batalha Múltipla|Batalha Real|Regras Normais|Regras Ajustadas|Sem Restricoes|Árvore de Batalha
57 Ajustar para o Nv. @ ou superior
61 Superbatalha Individual|Superbatalha em Dupla|Superbatalha Múltipla|Categoria Normal|Categoria Super|Categoria Hiper|Categoria Mestre|Nas Regras Normais, todos os Pokémon ficam no Nv. 50.|Nas Regras Ajustadas, Pokémon acima do Nv. 50\npassam para o Nv. 50.|Nas batalhas sem restricoes, todos os Pokémon\nmantêm seus níveis.|Na Árvore de Batalha, Pokémon acima do Nv. 50\npassam para o Nv. 50.|Na Batalha Real, Pokémon acima do Nv. 50\npassam para o Nv. 50.
73 ・Pokémon proibidos\n\n　@　@\n　@　@\n　@　@\n　@　@\n　@　@\n　@　@\n　@　@\n　@　@|・Itens proibidos\n\n　@　@\n　@　@\n　@　@\n　@　@\n　@　@\n　@　@\n　@　@\n　@　@|・Golpes proibidos\n\n　@　@\n　@　@\n　@　@\n　@　@\n　@　@\n　@　@\n　@　@\n　@　@
76 ・Pokémon proibidos\n\n　Nenhum|・Itens proibidos\n\n　Nenhum|・Golpes proibidos\n\n　Nenhum|Para saber mais sobre estas regras de batalha,\nacesse o site do Pokémon Global Link:\n@http://www.pokemon-gl.com/@\n\nUse um leitor de códigos QR para ler o código\nda próxima página e acessar a página com\ntodos os detalhes.''')
