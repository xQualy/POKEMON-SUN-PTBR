from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_series import series
series(73,r'''6 =Letra isolada da interface.
10 Resumo|Recuperar|Item segurado|Usar golpe|Voltar|Usar/Dar|Retirar|Mover|Inscrever|Retirar inscricao|Deixar Pokémon|Confirmar
23 Pokémon
25 Escolha um Pokémon.|Qual Pokémon quer mover?|Qual item quer mover?|Para onde quer mover?
30 Em qual Pokémon quer usar este item?|O que deseja fazer com @?|Que golpe @ deve usar?|Qual Pokémon quer enviar?|Com qual Pokémon quer batalhar?|Escolha um item na Bolsa para usá-lo ou\nentregá-lo a um Pokémon.|Retire o item que um Pokémon está segurando\ne guarde-o na Bolsa.|Mova o item que um Pokémon está segurando.|@ nao está segurando nada.|Você recebeu @\nde @.|Sua Bolsa está cheia. Nao é possível\nreceber o item.|Nao dá para usar isso nesse Pokémon.|O Pokémon nao tem PS suficientes...|@ mudou de Forma!|Nao dá para usar isso aqui.
50 Só pode participar um Pokémon.|Podem participar até dois Pokémon.|Podem participar até três Pokémon.|Podem participar até quatro Pokémon.|Podem participar até cinco Pokémon.|Proibido|@Primeiro@|@Segundo@|@Terceiro@|@Quarto@|@Quinto@|@Sexto@|Pode!|@Nao pode!@|@Já sabe@|@Indisponível@|Nao é permitido repetir Pokémon.|Há Pokémon segurando itens iguais.|A soma dos níveis dos Pokémon da equipe\npassou de @.|Há @ ou mais Pokémon Lendários.|O Pokémon de participacao obrigatória\nnao foi escolhido.|Os requisitos para participar da batalha\nnao foram cumpridos.|Comunicando. Aguarde...|TEMPO RESTANTE:
76 Aguardando...|Sim|Nao''')
