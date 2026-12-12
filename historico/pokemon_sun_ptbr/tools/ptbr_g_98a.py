from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_series import series
series(98,r'''0 Enfim chegou a hora de o meu talento\nflorescer!|Sim...\nEstou em plena flor...|Parece que o destino de toda flor é cair...|Confie no meu talento!\nVeja como eu floresco com graca!|Que pena... Faltou água...
5 Ei, qual é a sua?\nTá querendo me encarar?|Que foi agora?\nTá achando ruim alguma coisa?|Mas eu... Mas eu...\nBuááá!!|S-Se der briga, eu encaro!|Fiz tudo que pude! Nao me arrependo!
10 Nao me subestime! Sou o número um da escola!|He, he! E aí? Agora vai se lembrar de mim!|Sou o número um da escola... Só da escola...|Deixa comigo! Sou o número um da escola!|Eu era peixe grande na escola...\nE me afoguei no mar da vida...
15 He, he! Nao vou pegar leve!\nVamos nos divertir!|Aí, sim! Dei sorte!|Ganhar ou perder é divertido! Adoro batalhar!|Uma batalha e tanto! Vamos curtir juntos!|Ah, que legal! Vamos repetir qualquer dia!
20 Tudo pronto?|Que bom resultado!|De todo jeito, valeu!
24 Até mais! Esquenta com isso nao!
25 C-C-C-Calma. Vamos com calma.\nNao adianta se afobar.|Será que você... foi com calma demais?|Acho que fui com calma demais...|Comigo é na calma. C-C-C-Calma.|Quer saber? Acho que você leva a vida\ncom mais calma do que eu.
30 Poxa, que falta de consideracao!\nFalei pra me chamar quando tivesse batalha!|Ei, qual é a sua? É só isso?|Ei, você é uma figura!\nMe chama da próxima vez também!|Valeu por me escolher! Vamos com tudo!|Quêêê? Já acabou? Me chama de novo, hein!
35 Meus queridos Pokémon! Nao vou perder nunca!|Viu? Sabia! É que eu nunca perco!|M-Mas isso foi... É sério isso?|Meus queridos Pokémon! Nem pense em\ndeixar meus amores se machucarem!|Eeei! Meus Pokémon se machucaram!
40 T-Tenho coragem de sobra! V-Vou dar tudo de mim!|Viva, viva! Dei tudo de mim, mamae!|Mas eu dei tudo de mim... Mamae... Socorro...|Ué? Você nao é a minha mamae...|Vou voltar pra casa da mamae...
45 Achei você, Homem Mascarado!\nEu vou te enfrentar!|Uhu! A justica! A justica quase sempre vence!|Snif... O herói nao devia perder...|O herói da justica chegou!\nPode deixar comigo!|A justica nao costuma vencer?
50 Ainda nao tenho meus próprios Pokémon.\nPeguei os do meu irmao mais velho.|Ah... Ganhei... Sabia que meu irmao era demais!|E agora? Os Pokémon do meu irmao estao...|Vou dar tudo de mim com os Pokémon\ndo meu irmao mais velho!|Os Pokémon do meu irmao...\nSerá que ele vai ficar bravo comigo?
55 É que eu, sabe como é, nao faco ideia,\ntipo, do que eu tô fazendo aqui.|Eu, sabe, nao faco ideia do que acabou de rolar.|Entao, tipo, nao faco ideia do que tô fazendo.|Entao, é... Nao faco ideia de por que me chamaram.|Entao, eu, é... Nao faco ideia de por que, sabe,\ntenho que ir pra casa.
60 A garota mágica chegou! Vou te dar uma licao!|Hi, hi! Minha magia vai te transformar em Pokémon!|Aaah! Minha magia nao funciona!\nTem algo estranho com você!|A garota mágica chegou!\nÉ pra dar uma licao em todo mundo, né?|Ah! Minha magia acabou!\nPreciso fazer um sacrifício!
65 Nao entendo coisa difícil! Mas vou tentar!|Nao entendo coisa difícil! Mas ganhei!|Nao entendo coisa difícil! Foi por isso que perdi?
69 Nao entendo coisa difícil! Por isso eu perco!
70 Você acha mesmo que pode ganhar de mim?|Nem em um milhao de anos, né? Ohoho! Ohohohoho!|Que crianca metida! Vou contar pro meu papai!|Ah, deixa comigo! Pode sentar e assistir!|Foi porque você nao deu tudo de si! Se liga!
75 Vou me esforcar muuuuito! Você também, tá?|Eu me esforcei! Vai, continua tentando! Vai!|Eu me esforcei muuuuito! Foi tudo que deu! Foi!|Vou me esforcar! Só isso!|Eu me esforcei muuuuito! Você também!
80 Até um lance sem compromisso serve!\nQuero viver outro romance!|Mas eu vim pra cá achando que bastava\nachar um cara legal e forte...|O amor é como uma viagem, né?\nChega uma hora em que acaba.|Procuro um cara legal!\nVocê tem que me ajudar!|Nao achei nenhum cara legal...\nDa próxima vez eu dou o troco...
85 Ai... Minha barriga dói...\nDói demais... Aaai...|Uuui... Meu estomago vai entrar em erupcao...|Passar mal com a comida e a água é o verdadeiro\ncharme de viajar, né...|Ai... Minha barriga dói...\nÉ sinal de que estou em forma...|Minha dor de barriga passou...\nTalvez seja por isso que perdemos...
90 Aconteceu um monte de coisa,\ne eu vim me esconder aqui.|Guarde meu segredo, tá? Se contar, nunca vou te perdoar.|Já está na hora de mudar de rosto outra vez.|Vamos acabar logo com isso.\nNao quero chamar muita atencao!|Vamos logo, antes que alguém veja a gente...
95 Ah, nao...\nAté nesta regiao é assim...|Ah...\nNao aguento mais tanto tédio...|Onde quer que eu vá com meus Pokémon,\nas coisas nunca melhoram de verdade...|Que tédio... Vamos fazer isso juntos?|Até que foi divertido! Você manda bem!
100 Vim de longe e atravessei uma serra\níngreme para chegar aqui.|As escaladas fortaleceram meus Pokémon.|O caminho das batalhas é como uma montanha.\nA subida é íngreme nos dois.|Se você me chamou, deve ter uma montanha\nbem alta pra gente escalar.|Vamos ter que descer numa das últimas\nparadas antes do cume.
105 O durao dos duroes!\nEsse é o meu apelido!|Quer saber por que sou forte? Sou um durao!|Meu apelido de durao... Acho que agora é seu...|Chamou o durao? Claro! Deixa comigo!|Nao esquenta a cabeca...\nVocê também foi duro na queda...
110 Sim, chefe! Hora de treinar pancadas?|Sim! Sim, sim! Valeu por isso, chefe!|Sim! Sim, sim! Valeu por essa, chefe!|Sim, chefe! Ninguém me tira do ringue!|Sim! Valeu por essa!\nVamos treinar de novo qualquer dia!''')
