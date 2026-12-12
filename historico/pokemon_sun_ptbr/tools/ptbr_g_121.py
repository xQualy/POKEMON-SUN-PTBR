from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
for part in r'''121
0 Quer completar a Pokédex de Alola? Uma boa é\ntrocar Pokémon com os amigos, zzt-zzt!
1 Batalhe com vários Treinadores pra encontrar\nPokémon diferentes pra sua Dex, zzt-zzzzt!
2 Alguns Pokémon só aparecem pra quem mergulha\nde cabeca no dia a dia de Alola! Zzzt!\r\nSabe, colher Frutazzz, chocar Ovozzz...
3 Aham! É desse jeito que eu gosto, zzt!\c\nVocê já conheceu um monte de Pokémon aqui em\nAlola, hein, @{garotao|garota esperta}? Zzz-zzzzt!
4 Vou contar um segredo! Tem lugar onde à noite\naparecem Pokémon bem diferentes dos de dia! Zzrrrt!
5 Kzzzzrrt?! Você já viu tanto Pokémon assim?!\nEu sabia que escolhi bem meu Treinador! Zzt-zzt!
6 Mas que zzzzt?!\nFalta tao pouco pra completar a Pokédex de Alola!\c\nParece que o sonho da Pokédex completa vai se\nrealizzzar! Eu sabia que você conseguia!
7 Zzzzrrrttt!!! Kzzt! Kzzt! Kzzrrrttt!\c\nVocê conseguiu...\nConseguiu mesmo!\c\nCompletou a Pokédex de Alola! Zzzt-zzt!\nConheceu todos os Pokémon que vivem em Alola!\c\nQue sorte a dos meus circuitozzz! Aqui na Dex\nconheci tantos Pokémon diferentes e vivi todas\r\nessas aventuras incríveis com você!\c\nParabéns! Você merece cada elogio!
8 Viu grama alta? Mergulhe de cabeca! Encontros\nincríveizzz com novos Pokémon te esperam!
9 Às vezezzz até os Pokémon curtem a vida na cidade...\nProcure nos gramados da Cidade de Hau’oli!
10 Pradozzz cheios de flores sao raros em Alola...\nQuem sabe escondem Pokémon raros também?
11 Zzzzmmm! Está quase lá, @{garotao|garota esperta}!\nFalta pouco pra completar a Pokédex de Melemele!
12 Parabénzzz! Você conseguiu!\nConheceu todos os Pokémon de Melemele!
13 É sua segunda Pokédex de ilha, zzz!\nTem tanto Pokémon novo pra descobrir!
14 Tem muito lugar pra pescar na Ilha de Akala.\nAlguns Pokémon só aparecem no anzol, zzz!
15 Nas costas de Lapras, dá pra pescar enquanto\nnavega por aí. Só nao me deixe cair, zzz!
16 Só mais um esforco e sua Pokédex de Akala fica\ncompleta! Nada de desistir agora! Zzt-zzt!
17 Parabénzzz! Você conseguiu!\nConheceu todos os Pokémon de Akala!
18 Agora é a vez da Pokédex de Ula’ula!\nAinda tem um monte de Pokémon pra você ver, zzz!
19 Tem Pokémon que só evolui em certas condicoezzz,\ncomo estar num lugar ou horário específico. Sabia?
20 Tem muito Pokémon no Deserto de Haina que você\nnao acha em outro lugar de Alola. Nao tem jeito, zzt!
21 Sabia que alguns Pokémon só vivem nos arredores\ndo Monte Hokulani? Zzzmmm?
22 Parabénzzz! Você conseguiu!\nConheceu todos os Pokémon de Ula’ula!
23 Tem muito Pokémon grande na Ilha de Poni...\nMaiorezzz que os das outras ilhas!
24 Ouvi que tem Pokémon que evolui por amizade.\nEu adoro você! Cadê minha evolucao, hein? Zzz?
25 Pra completar a Pokédex, uma hora vai ter que\nbatalhar com os Pokémon Espírito Nativo nas ruínazzz.\r\nVocê já sabia, né? Zz-zz-zz!
26 Entao, se exizzztir outro mundo igualzinho a este,\nmas que nao seja este aqui...\c\nSerá que os Pokémon de lá seriam parecidos com\nos daqui... mas um pouquinho diferentes?
27 Parabénzzz! Você conseguiu!\nConheceu todos os Pokémon de Poni!
28 Que tal dar uma olhada no Pokémon que você\nacabou de pegar, hein? Zzz!
29 Vamos ver em que Pokémon seu parceiro evoluiu?\nZz-zz-zz!
30 Opa! Que tal ver que Pokémon acabou de sair\ndesse Ovo, hein? Zzz!
31 Ei! Vamozzz ver que Pokémon é esse!
32 Parabénzzz! Você registrou um Pokémon na Pokédex.\nDia de marcar em vermelho... da minha cor!
33 Eita! Você tá pegando fogo!\c\nRegistrou todos os Pokémon de uma página!\nParece até que estamos jogando bingo! Zz-zz-zz!
34 Zzzrt! Você registrou um Pokémon Espírito Nativo!\nSe eu fosse você, ia logo dar uma olhada!
35 Zzzrt! Você registrou um Pokémon Lendário!\nIsso é... lendário! Vamozzz conferir!
36 Primeira etapa vencida! Zzz-zzt!\nContinue preenchendo a Pokédex de Melemele!
37 Parece que você já conhece bem os Pokémon\nda Ilha de Melemele, hein? Zzz!
38 Já passou da metade da Pokédex de Melemele!\nTá rolando fácil feito uma Poké Bola, zzz!
39 Zzt! Com tanta coisa na Pokédex de Melemele,\naposto que você já pode até ensinar ao professor\r\numa coisinha ou outra sobre os Pokémon da ilha!
40 Zzt! Tá quase! Já dá até pra sentir o gozzzinho!\nFalta tao pouco pra completar a Pokédex de Melemele!
41 Conseguiu! A Pokédex de Melemele está completa!\nZz-zz-zz! Você é demais!
42 Primeira etapa vencida! Zzz-zzt!\nContinue preenchendo a Pokédex de Akala!
43 Parece que você já conhece bem os Pokémon\nda Ilha de Akala, hein? Zzz!
44 Já passou da metade da Pokédex de Akala!\nTá rolando fácil feito uma Poké Bola, zzz!
45 Zzt! Com tanta coisa na Pokédex de Akala,\naposto que você já pode até ensinar ao professor\r\numa coisinha ou outra sobre os Pokémon da ilha!
46 Zzt! Tá quase! Já dá até pra sentir o gozzzinho!\nFalta tao pouco pra completar a Pokédex de Akala!
47 Conseguiu! A Pokédex de Akala está completa!\nZz-zz-zz! Você é demais!
48 Primeira etapa vencida! Zzz-zzt!\nContinue preenchendo a Pokédex de Ula’ula!
49 Parece que você já conhece bem os Pokémon\nda Ilha de Ula’ula, hein? Zzz!
50 Já passou da metade da Pokédex de Ula’ula!\nTá rolando fácil feito uma Poké Bola, zzz!
51 Zzt! Com tanta coisa na Pokédex de Ula’ula,\naposto que você já pode até ensinar ao professor\r\numa coisinha ou outra sobre os Pokémon da ilha!
52 Zzt! Tá quase! Já dá até pra sentir o gozzzinho!\nFalta tao pouco pra completar a Pokédex de Ula’ula!
53 Conseguiu! A Pokédex de Ula’ula está completa!\nZz-zz-zz! Você é demais!
54 Primeira etapa vencida! Zzz-zzt!\nContinue preenchendo a Pokédex de Poni!
55 Parece que você já conhece bem os Pokémon\nda Ilha de Poni, hein? Zzz!
56 Já passou da metade da Pokédex de Poni!\nTá rolando fácil feito uma Poké Bola, zzz!
57 Zzt! Com tanta coisa na Pokédex de Poni,\naposto que você já pode até ensinar ao professor\r\numa coisinha ou outra sobre os Pokémon da ilha!
58 Zzt! Tá quase! Já dá até pra sentir o gozzzinho!\nFalta tao pouco pra completar a Pokédex de Poni!
59 Conseguiu! A Pokédex de Poni está completa!\nZz-zz-zz! Você é demais!
60 Zzzt! Que ritmo bom, hein? Continue assim e você\nvai achar todos os Pokémon de Alola!
61 Já está quase com 100 Pokémon na Dex, zzz!\nQuanto Pokémon diferente existe, né?\r\nTem até unzzz tao incríveis... quanto eu! Zz-zz-zz!
62 Já passou da metade da Pokédex de Alola!\nTá rolando fácil feito uma Poké Bola, zzz!
63 Desse jeito, logo você vai ser especialista nos\nPokémon da regiao de Alola inteirinha! Zz-zzt!
64 Só falta aquele último esforco! Zzzt!\nVocê consegue! Complete a Pokédex de Alola! Zz-zzt!
65 Contagem regressiva! Meus circuitozzz até formigam!\nVocê vai mesmo conseguir! Vai completar a Pokédex\r\nde Alola inteirinha, né?! Que talento! Zz-zz-zz!
66 GOOOOOL! Você conseguiu! Conseguiu mesmo!\nCompletou a Pokédex de Alola! Zzz-zzzzzt!
177 Zzzrt?! É um Pokémon nao identificado!\nVá conferir depressa!
178 Zzzrt?!\nEsse Pokémon... Nem sei como descrever...\r\nMas meus circuitozzz estao formigando!
179 Zzzrk?! Espere... Issso é...\nÉ um Pokémon Mítico?!'''.strip().split('\n#'):
    n,v=part.split('\n',1)
    entries(int(n),v,'game_text')
