"""Story continuation: Guzma in Malie and the road to Aether House."""
from story_batch import put
from text_codec import make_branch

put(219,{
0:r'Parabéns por concluir sua prova!\c\nE você, Sophocles,\nfoi muito bem como capitao.[VAR 0114(001C)]',
1:'Eu estava muito nervoso...[VAR 0114(0010)]',
2:r'Nao se preocupe. Tenho certeza de que fiz\na escolha certa ao nomear você capitao.\c\nMesmo você sendo meu primo.[VAR 0114(001C)]',
3:r'Geralmente, é o kahuna da ilha\nquem escolhe os capitaes.\c\nMas há certas circunstancias, hum,\nincomuns aqui em Ula’ula.[VAR 0114(001C)]',
4:'E foi assim que acabei virando capitao...[VAR 0114(0010)]',
5:'Mas você foi muito bem, [VAR TRNAME(0000)].[VAR 0114(0010)]',
6:r'Entendo...\nEntao deixe-me recompensar você![VAR 0114(001C)]',
7:r'Este é um dos Cristais Z que reuni\nhá muito tempo no meu desafio das ilhas,\r\nprovando minha forca e a dos meus Pokémon.\c\nAcho justo que agora ele passe para você.\nAceite e faca bom uso dele.[VAR 0114(001C)]',
8:r'E, já que terminamos aqui, [VAR TRNAME(0000)]...\nPosso pedir um favor?\r\nO professor Kukui esqueceu isto.[VAR 0114(001C)]',
9:r'Ele disse que voltaria ao Jardim de Malie.\nPode levar para ele?[VAR 0114(001C)]',
10:'Talvez possamos batalhar na próxima vez...[VAR 0114(0010)]',
})
put(220,{
0:r'Vamos! Anda logo!\nTemos que chegar no Jardim de Malie, rápido![VAR 0114(0031)]',
1:r'Isso! Vamos acabar com aquele bobo\ndo Kukui de uma vez por todas![VAR 0114(0032)]',
})
put(221,{
0:r'Ei, ei, ei!\nEspera ai, senhor Kukui![VAR 0114(0031)]',
1:r'Quer criar uma Liga Pokémon?\nSó tem pedra nessa cabeca?[VAR 0114(0032)]',
2:'Quatro turnos![VAR 0114(0005)]',3:'Hein?[VAR 0114(0031)]',
4:r'Podem vir, os dois! Eu pesquiso\ngolpes Pokémon, entao estou sempre\r\npronto pra batalha, pode apostar!\c\nEncaro vocês numa Batalha Real e resolvo tudo\ncom um Ataque Veloz e um ou dois Incinerar!\c\nPra ser o melhor, tem que vencer o melhor![VAR 0114(0005)]',
5:'Qual é, tá falando sério?[VAR 0114(0031)]',
6:'T-tá bom! Você que pediu![VAR 0114(0032)]',
7:'Mostre pra eles, professor!',8:'Seus cabecas-ocas, saibam seu lugar!',
9:r'Batalha Real, hein? Boa ideia, Kukui.\nAssim dá pra dar uma surra em três\r\nPokémon de uma vez, né?[VAR 0114(0030)]',
10:'É o Guzma...',
11:'O chefe nos honrou com sua presenca![VAR 0114(0031)]',
})
put(222,{
0:r'O chefe odiado que te derruba,\nte derruba de novo e nao dá descanso...\r\nIsso mesmo. O temido Guzma chegou![VAR 0114(0017)]',
1:'Saudacoes, público apavorado![VAR 0114(0017)]',
2:r'Hoje temos um confronto emocionante!\nNo canto adversário, o professor Pokémon Kukui!\r\nE neste canto, o chefe da Equipe Skull\r\ne o sujeito mais durao daqui: Guzma![VAR 0114(0017)]',
})
put(223,{
0:r'Aqui estamos, Kukui...\c\nDois rejeitados que nunca\nconseguiram virar capitaes.[VAR 0114(0017)]',
1:r'Alola tem essas tradicoes velhas e mofadas:\nos kahunas, os capitaes...\c\nJá passou da hora de largar toda essa bobagem\ne criar algo novo pra gente.\r\nPode crer, eu entendo.[VAR 0114(0017)]',
2:r'Mas nao se engane, Kukui.\nNao precisamos de uma Liga Pokémon.\c\nAfinal, todo mundo já sabe quem é\no Treinador mais forte destas ilhas![VAR 0114(0017)]',
3:r'Fale por você, Guzma.\c\nEu nao fracassei em virar capitao.\nEscolhi nao ser. Tinha outros sonhos, sabe?[VAR 0114(0005)]',
4:r'Queria descobrir quais golpes seriam\nfortes o bastante pra vencer o velho Hala...\r\nE enfim achei o que procurava.\c\nOs golpes mais fortes sao os que\no Treinador e seu Pokémon escolhem juntos...\r\nNo calor do momento, quando mais importa.[VAR 0114(0005)]',
5:r'Foi quando soube que precisava criar uma\nLiga Pokémon, pra todos terem a chance\r\nde chegar ao limite com suas equipes\r\ne descobrir aquele golpe perfeito!\c\nVamos ver, Guzma! Mostre seus golpes\ne prove que nao é só conversa!\c\nIsso se for capaz, é claro...[VAR 0114(0005)]',
6:r'Nao é, [VAR TRNAME(0000)]?\nVocê concorda?[VAR 0114(0005)]',
7:'Isso mesmo',8:'O quê?',
9:'Entao você é '+make_branch('GENDBR',0x00FF,'um garoto','uma garota')+r' do desafio das ilhas?\nNao parece ser o neto do Hala.[VAR 0114(0017)]',
10:r'Esta pessoa é [VAR TRNAME(0000)].\n'+make_branch('GENDBR',0x00FF,'Ele','Ela')+r' se mudou pra Alola há pouco tempo.\c\nDescobertas! Experiências novas! Aventuras!\n'+make_branch('GENDBR',0x00FF,'Ele','Ela')+' está adorando cada minuto![VAR 0114(0005)]',
11:'[VAR TRNAME(0000)] e '+make_branch('GENDBR',0x00FF,'seu','seu')+r' [VAR PKNAME(0001)] podem\nusar golpes muito poderosos.\c\nSe acha que é o mais forte destas ilhas, Guzma,\npor que nao batalha com '+make_branch('GENDBR',0x00FF,'ele','ela')+'?[VAR 0114(0005)]',
12:'Tsc! Esse fanático por golpes tá me tirando do sério![VAR 0114(0017)]',
13:'Você tem uma Pulseira Z, hein, crianca?[VAR 0114(0017)]',
14:r'Pra que se dar ao trabalho de fazer esse desafio?\nQual é a graca?[VAR 0114(0017)]',
15:'Vou ficar mais forte',16:'É isso que quero descobrir',
17:r'Nao vai, sua crianca idiota!\c\nOlha bem, Kukui.\c\nUm dia vou destruir você.\nMas antes destruo tudo que é importante pra você![VAR 0114(0017)]',
18:r'Ha! Você nem sabe por que faz isso.\c\nOlha bem, Kukui.\c\nUm dia vou destruir você.\nMas antes destruo tudo que é importante pra você![VAR 0114(0017)]',
19:r'Quer ver como é a destruicao?\nAqui está ela em pessoa: eu, Guzma![VAR 0114(0017)]',
20:r'Guzma!!!\nQual é o seu problema?!\c\nAgora é a hora de sua tao falada equipe\nse soltar e destruir tudo![VAR 0114(0017)]',
21:r'É [VAR TRNAME(0000)], né?\c\nVou lembrar de você... como alguém em quem\nvou adorar dar uma surra a qualquer hora![VAR 0114(0017)]',
22:r'Nao mexe com o chefe!\nNao vai querer que ele fique sério![VAR 0114(0031)]',
23:r'Agora a Equipe Skull vai ter que lamber as feridas!\nPerdeu para '+make_branch('GENDBR',0x00FF,'um garoto','uma garota')+' que só estava fazendo as provas!',
24:r'Aue, [VAR TRNAME(0000)]!\nVocê é um Treinador e tanto!',
})
put(224,{
0:'Uhu, [VAR TRNAME(0000)]![VAR 0114(0005)]',
1:r'Que belos golpes!\nMinha alma está até tremendo![VAR 0114(0005)]',
2:r'Ah, é! Quase esqueci de te dar\numa coisa superimportante!\c\nAqui, parceiro. É o Cristal Z\npara [VAR PKNAME(0002)]...\r\nA evolucao de [VAR PKNAME(0001)],\r\nque você escolheu![VAR 0114(0005)]',
3:r'E, hum, sobre essa máscara ai,\n[VAR TRNAME(0000)]...\c\nFoi Molayne que te deu, né?\c\nSe nao se importar, fico com ela. Vou garantir\nque volte direitinho pro Royal Mascarado...[VAR 0114(0005)]',
4:'Você entregou a máscara ao professor!',
5:r'E o que houve com a Lílian?\nPerdeu ela por ai, [VAR TRNAME(0000)]?[VAR 0114(0005)]',
6:'Estou bem aqui.[VAR 0114(0006)]',7:'E Acerola também![VAR 0114(0011)]',
8:r'E o Hau... deve estar em alguma\nloja de malasadas, né?[VAR 0114(0005)]',
9:r'Você e o professor enfrentaram aqueles\ncapangas horríveis da Equipe Skull, [VAR TRNAME(0000)]?\r\nSó de pensar nisso já fico preocupada...\r\nEles parecem assustadores...[VAR 0114(0006)]',
10:r'Acha mesmo? Nao sei. Pra mim, trocar\nalguns golpes numa batalha é o jeito\r\nmais rápido de conhecer alguém.[VAR 0114(0005)]',
11:r'Bom, vou subir o Monte Lanakila.\c\nPreciso garantir que a Liga Pokémon fique\npronta e que todos tenham a chance\r\nde encontrar seu golpe perfeito!\c\nContinue treinando no desafio das ilhas,\n[VAR TRNAME(0000)], e um dia\r\nvocê chega lá![VAR 0114(0005)]',
12:r'[VAR TRNAME(0000)]...\nTome cuidado para nao exigir demais de si.[VAR 0114(0006)]',
13:r'[VAR TRNAME(0000)]!\nPassou na prova do Sophocles, né?\c\nQue bom!\nA próxima prova fica depois da Rota 11.\r\nPassando pela Vila Tapu, sabe?\c\nSe perder o caminho, peca ajuda a um policial.\nEles estao aqui para ajudar, né?[VAR 0114(0011)]',
14:r'Agora, Lílian, você vem\nfazer umas compras comigo![VAR 0114(0011)]',
})
put(225,{
0:r'Saudacoes, participante do desafio.\c\nDeixe-me ver sua colecao de Cristais Z.',
1:r'Parece que você ainda nao ganhou\nseu Electrium Z, nao é?\c\nPegue o onibus que sai da Rota 10\ne conclua a prova que espera por você\r\nno Observatório Hokulani!',
2:'Oh! Veja esse Electrium Z amarelo deslumbrante!',
3:'Agora vou ter que abrir a passagem para você!',
4:r'Mais adiante, você encara a prova do tipo Fantasma.\nEspero que goste!',
5:r'O Deserto de Haina...\nÉ um lugar bem divertido, nao acha?',
})
put(226,{
0:'Saudacoes, [VAR TRNAME(0000)].[VAR 0114(000B)]',
1:r'Bom encontrar você!\nEu estava à sua procura.\c\nSe vai viajar por Ula’ula,\no melhor é montar em Mudsdale.\c\nNao precisa hesitar.\nConsidere um agradecimento pela Ilha Akala.[VAR 0114(000B)]',
2:'Mudsdale foi registrada no seu Pager de Montaria!',
3:r'Foi descuido meu nao registrá-la\nquando nos encontramos em Malie.\c\nFiquei tao impressionada com a adorável\nLílian que acabei esquecendo.\c\nNao é como se eu estivesse esperando\nvocê passar por dificuldades![VAR 0114(000B)]',
4:'Ni-hiii!',
5:r'Se procura a próxima prova, siga\nem frente por aqui até a Vila Tapu.\c\nVou torcer por você no desafio das ilhas![VAR 0114(000B)]',
},preserved=(4,))
put(227,{
0:'[VAR TRNAME(0000)]![VAR 0114(0007)]',
1:r'Sophocles me contou tudo!\c\nVocê ajudou ele a testar aquele negócio, né?\nA máquina de chamar o Totem ou algo assim?\c\nAcho que eu fui a cobaia número dois!\nMas consegui passar na prova.\r\nTalvez até tenha ficado mais forte, hein?[VAR 0114(0007)]',
2:r'Aqui, [VAR TRNAME(0000)]!\nQuero te dar isto![VAR 0114(0007)]',
3:r'Você nao sabe falar baixo?\c\nNunca ouviu dizer\nque o silêncio vale ouro?[VAR 0114(0013)]',
4:'Ah! Ele voltou![VAR 0114(0007)]',
5:r'Escutem. A Equipe Skull procura\num Pokémon chamado Cosmog...\c\nVocês dois sabem de alguma coisa?[VAR 0114(0013)]',
6:r'O quê?!\c\nN-nao que a gente fosse te contar![VAR 0114(0007)]',
7:r'Entao sabem de algo.\c\nOlhem...\nCosmog nem é um Pokémon forte.\c\nMas pode chamar Pokémon tao fortes\nque vocês nem imaginam. É assustador.\c\nSe isso acontecesse,\nseria um desastre para Alola...[VAR 0114(0013)]',
8:r'Um desastre? Tipo... um desastre mesmo?\nE o que a gente faz pra impedir?[VAR 0114(0007)]',
9:r'Protejam-no! Se sabem onde Cosmog está\nou descobrirem algo... mantenham-no seguro!\c\nSei que trabalho para a Equipe Skull agora,\ne talvez nao confiem em mim ou nao liguem...\r\nMas vou dizer isto uma vez só.\c\nVocês têm que proteger Cosmog...\nCuste o que custar![VAR 0114(0013)]',
10:r'Ainda nem entendo como a Equipe Skull\nficou sabendo de Cosmog...[VAR 0114(0013)]',
11:r'Como assim, custe o que custar?\nVai deixar a gente sem explicacao?![VAR 0114(0007)]',
12:r'[VAR TRNAME(0000)]...\c\nSe eles estao mesmo atrás de Cosmog...\nSerá que a Lílian vai ficar bem?[VAR 0114(0007)]',
13:r'Nao entendi direito o que tá acontecendo,\nmas temos que proteger os dois, né?!\c\nJá sei o que vou fazer...\nEncarar a próxima prova pra ficar mais forte![VAR 0114(0007)]',
14:r'Vou completar meu desafio das ilhas,\nfazer Tapu Koko reconhecer minha forca\r\ne me tornar o próximo kahuna da ilha!\c\nQuero que cada vez mais pessoas\nse divirtam batalhando pra ver quem ganha!\c\n[VAR TRNAME(0000)]!\nVamos nos tornar campeoes de verdade![VAR 0114(0007)]',
},preserved=(0,))
put(228,{
0:r'Saudacoes, participante do desafio!\nSinto muito, esta é a barreira de um capitao.\c\nSó pode passar por aqui\nquem concluiu a prova do tipo Fantasma.',
1:r'Oh! Isso ai é um Ghostium Z!\c\nEntao deixe-me tirar isto\ndo seu caminho! Só um segundo...',
2:r'Depois desta passagem fica\no vasto Deserto de Haina.\r\nEle muda um pouco a cada dia por causa dos ventos.',
3:r'Ah, ei! Hum, se tiver uma sobrando...\nSerá que poderia me dar uma Água Fresca?',
4:r'Ah! Obrigado!\nTome isto em troca.\c\nSao Orbes de Adrenalina.\c\nVocê nao acha que os Pokémon chamados\npara ajudar numa batalha parecem mais fortes?\r\nE até com mais chance de serem Brilhantes?',
5:r'Meu parceiro é um Poliwhirl com Absorcao de Água.\nEle adora um banho de vez em quando.',
6:r'Obrigado pela vontade de ajudar!\nMas parece que você nao tem Água Fresca.\c\nSe lembrar de mim, quem sabe pode trazer\numa na próxima vez que passar por aqui!',
7:r'Entendo! Suas Águas Frescas sao preciosas.\c\nMas, se lembrar de mim, pode trazer\numa extra para mim na próxima vez!',
8:'Po...',9:'Whirrrrrrlll!!!',
},preserved=(8,9))
put(230,{
0:r'Ufa... Olha, [VAR TRNAME(0000)]!\c\nParece que estamos quase na Casa Aether,\nonde a capita deve estar, né?[VAR 0114(0007)]',
1:r'Ei, olha! Operários!\nDeve ser disso que Kukui estava falando!\c\nEntao estao mesmo construindo uma Liga Pokémon\nlá no topo do Monte Lanakila...[VAR 0114(0007)]',
2:r'O professor me contou que as Ligas Pokémon\nde outras regioes têm quatro Treinadores\r\nfortes demais, chamados de Elite dos Quatro![VAR 0114(0007)]',
3:r'A Elite dos Quatro e nossos kahunas...\nQuem será que é mais forte?\r\nNao vejo a hora de descobrir![VAR 0114(0007)]',
})
