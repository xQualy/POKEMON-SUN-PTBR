from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_dex import dex
dex(r'''10 Para se defender das aves Pokémon, solta pelas antenas um cheiro fortíssimo. Mesmo assim, costuma virar presa delas.|É fácil de pegar e cresce rápido. Por isso, é um dos Pokémon mais recomendados a Treinadores iniciantes.
11 Sua casca está cheia de vísceras moles. Quase nao se mexe para nao correr o risco de derramá-las sem querer.|Sua casca é dura, mas ainda é uma casca de inseto. Como ela pode se partir, é melhor evitar batalhas intensas.
12 Um exame atento de seus grandes olhos revela que cada um deles é formado por uma infinidade de olhos minúsculos.|Quando outro Pokémon o ataca, defende-se batendo as asas e espalhando escamas venenosas.
19 Seus incisivos crescem até o fim da vida. Se o Treinador nao lhe der uma lima para roer, rói batentes de portas, pés de mesa e mais.|Sua resistência permite que viva até em locais imundos. Sem controle, sua populacao se multiplica rapidamente.
20 As membranas entre os dedos das patas traseiras fazem dele um ótimo nadador. Cruza rios e às vezes até oceanos.|É bem mais violento do que parece. Nao aproxime a mao de seu rosto. Ele pode arrancá-la com uma só mordida.
21 Voa mal por ter asas curtas. Corre de um lado para o outro na grama alta, dando bicadas em Pokémon do tipo Inseto.|Agricultores com plantacoes infestadas de Pokémon insetos apreciam o apetite voraz de Spearow e cuidam dele.
22 É forte e tem excelente resistência. Consegue voar sem parar um dia inteiro, mesmo levando uma carga pesada.|Pinturas em murais de tempos muito antigos retratam um Pokémon parecido com Fearow.
25 Há pouco tempo, anunciaram um plano de reunir muitos Pikachu para criar uma usina elétrica.|Acumular eletricidade é da sua natureza. Às vezes se estressa quando nao consegue descarregar toda a energia.
26 Libera choques de até 100.000 volts. Quando se agita, é capaz de derrubar até um elefante indiano.|Fica agressivo quando acumula eletricidade. Nessas horas, até seu Treinador precisa ter cuidado para evitar um ataque.
27 Consegue se enrolar como uma bola. É assim que atravessa o deserto, rolando em alta velocidade.|Costuma viver em desertos e regioes áridas, onde nao chove. Cava buracos para capturar Pokémon do tipo Inseto.
28 Suas garras e espinhos afiados quebram com frequência. Como voltam a crescer no dia seguinte, a perda nem o incomoda.|Usa as garras para subir em árvores e se enrola numa bola de espinhos, pronto para cair sobre a primeira presa que aparecer.
35 Seu jeito e sua aparência adoráveis conquistam pessoas de todas as idades. Mas há poucos exemplares.|Nas noites de lua cheia, reúnem-se para dancar. Um campo magnético anormal envolve toda a área ao redor.
36 Evitam se mostrar aos humanos. Vivem tranquilamente em grupos no coracao das montanhas.|Diz a tradicao que quem vê um par de Clefable passar aos saltinhos pode esperar um casamento feliz.
37 Sua bela pelagem e suas caudas o tornaram muito popular. Conforme cresce, suas caudas se dividem, formando outras.|As chamas que saem de sua boca lembram espíritos dos mortos. Há quem confunda esse fogo com um fantasma.
38 Segundo a lenda, este Pokémon místico surgiu quando nove santos se fundiram em um só.|Dizem que vive mil anos. Controla o fogo com poderes sobrenaturais e pode carbonizar suas presas quando quiser.
39 Infla muito a barriga e canta uma melodia misteriosa. Quem a ouve sente sono na mesma hora.|A extensao vocal de Jigglypuff passa de 12 oitavas, mas o talento de cada um para o canto depende do próprio esforco.
40 Troca a pelagem fina na mudanca das estacoes. As pessoas recolhem o pelo e o transformam em um fio luxuoso.|Quando inspira, infla... e infla... e infla. Os Wigglytuff competem para ver quem consegue inflar mais.
41 Dorme em cavernas durante o dia. Como nao tem olhos, emite ondas ultrassonicas para se orientar durante o voo.|A luz do sol queima sua pele. A frequência das ondas ultrassonicas varia um pouco de uma colonia para outra.
42 Suas presas grossas sao ocas como canudos e, por isso, mais frágeis do que parecem. Sao próprias para sugar sangue.|Às vezes, bebem tanto sangue que nao conseguem mais voar. Caem no chao e viram alimento para outros Pokémon.
46 Por mais que coma, os cogumelos que crescem em suas costas roubam quase todos os nutrientes que ingere.|Nas costas brotam cogumelos chamados tochukaso. Secos e moídos, servem para fazer um remédio que prolonga a vida.
47 O grande cogumelo nas costas controla seu corpo. Costuma disputar território com Shiinotic.|Espalha esporos tóxicos pelo chapéu do cogumelo. Depois de colhidos, eles podem ser postos de molho e fervidos para fazer remédios.
50 Rói raízes de plantas no subsolo. Pode ser uma verdadeira praga para quem cultiva hortalicas sensíveis a seus ataques.|Muitos agricultores criam Diglett com carinho porque seus excrementos enriquecem o solo onde vive.
51 Os trigêmeos se movem em conjunto. A forca do trabalho em equipe permite que este Pokémon cave até 60 milhas de profundidade.|Apesar da proximidade com agricultores e outras pessoas, ninguém jamais viu as partes de seu corpo que ficam sob a terra.
52 Passa o dia deitado e só se anima ao entardecer. À noite, percorre a cidade em busca de moedas perdidas.|Adora coisas brilhantes. Vive brigando com Murkrow quando os dois tentam pegar a mesma presa.
53 Tem temperamento violento e ataca quem o encara. Suas garras afiadas abrem feridas profundas.|É muito convencido, embora menos que o Persian de Alola. Fazer amizade com este Pokémon é bem difícil.
54 Suas dores de cabeca sao tao fortes que o fazem chorar. Por causa delas, às vezes usa a psicocinese sem querer.|Sofre de dores de cabeca constantes. Quanto mais intensa a dor, mais poderosa se torna sua psicocinese.
55 Dizem que a parte vermelha de sua testa dá poderes sobrenaturais a quem a possui. Por isso, foi muito cacado no passado.|Nada junto às margens dos lagos e captura Pokémon peixes. Leva as presas para a margem e as devora em silêncio.
56 Pode se enfurecer do nada. Todos fogem quando ele perde o controle, e a solidao só aumenta sua raiva.|Fica tao cansado de se enfurecer que adormece. Mas a raiva ecoa nos sonhos e o desperta, o que o enfurece de novo.
57 Já houve casos em que morreu de tanta raiva. Após a morte, porém, seu rosto ganha uma expressao serena.|Alguns pesquisadores defendem a teoria de que Primeape continua furioso até dentro da Poké Bola.
58 É esperto e leal, mas late em tom de ameaca se um estranho tenta invadir seu território.|Apesar da aparência fofa, se você se aproximar do Growlithe de outro Treinador, ele vai latir e morder.
59 Forte, belo e majestoso, este Pokémon está presente em antigas histórias do folclore oriental.|O fogo que arde em seu corpo fornece energia para correr grandes distancias. Aparece em muitas lendas.
60 A espiral na barriga revela seus órgaos internos por transparência. Se ficar esbranquicada, é sinal de doenca.|Ainda nao anda muito bem. Cabe ao Treinador ensinar este Pokémon a andar praticando com ele todos os dias.''')
