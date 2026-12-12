from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_series import series
series(118,r'''0 Progresso da Pokédex
4 Pokédex de Alola|Pokédex de Melemele|Pokédex de Akala|Pokédex de Ula’ula|Pokédex de Poni
10 Avaliacao da Pokédex
15 Ilha de Melemele|Ilha de Akala|Ilha de Ula’ula|Ilha de Poni
20 Habitat|Aparência/Grito
23 Macho|Fêmea
26 Altura|Peso
29 =Formato de altura em pés e polegadas.|=Formato de peso em libras da versao USA.|Zoom|Girar|Grito|Acao|Habitat desconhecido|Vive em outra ilha.
42 Nao há código QR porque você ainda nao\npegou este Pokémon.|Qual Pokédex quer que Rotom avalie?
45 Os dados de @ serao incluídos\nna Pokédex!|Registro concluído!|Avancar|Quer dar um apelido a @?|Sim|Nao
52 Para onde deseja enviar @?|Adicionar à equipe|Enviar para uma Caixa|Escolha um Pokémon da equipe para substituir.|@ entrou na sua equipe.|@ entrará na sua equipe e\n@ irá para uma Caixa.|@ foi para uma Caixa!|@ está com @@.\nO que deseja fazer com o item?|Guardar na Bolsa|Enviar assim para a Caixa|Você guardou @ na Bolsa.|Sua Bolsa está cheia!|Retirar @
66 Item retirado: @.|Ver resumo de @|Ver resumo dos Pokémon da equipe|Ordenar|Nome|Tipo 1|Tipo 2|Cor|Formato|Aparência|Encontros|Por número|A→Z|Mais pesado→Mais leve|Mais leve→Mais pesado|Mais alto→Mais baixo|Mais baixo→Mais alto|Vermelho|Azul|Amarelo|Verde|Preto|Marrom|Roxo|Cinza|Branco|Rosa|Megaevolucao|Brilhante|Já capturado|Ainda nao capturado
100 Redefinir|Confirmar|Deseja sair sem alterar as configuracoes?|Resultado da busca
105 Este é um Pokémon especial.\nNao há código QR.
108 Se trocar esse Pokémon, você nao poderá\ncontinuar sua aventura!|@ vai para uma Caixa.\c\nRecolha a Poké Bola.|Alola''')
