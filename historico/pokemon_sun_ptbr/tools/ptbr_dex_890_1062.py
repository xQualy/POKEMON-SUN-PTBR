from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_dex import dex
dex(r'''890 Esta é a forma de Castform quando fica encharcado de chuva. Ao apertar seu corpo, sai água como de uma esponja.|Esta é a forma de Castform durante um aguaceiro. Seu corpo retém umidade e fica escorregadio.
891 É a forma que Castform assume quando fica coberto de neve. Seu corpo fica parecido com gelo, a uma temperatura próxima de -5 graus Celsius.|É a forma que Castform assume numa chuva de granizo. Sua pele fria é lisa como gelo.
893 Agita os pelos das costas como se batesse asas, lancando uma aura intimidadora na direcao dos adversários.|A energia da Megaevolucao faz seus pelos se arrepiarem. O que se vê nas costas parece um par de asas, mas ele nao consegue voar.
894 O excesso de energia da Megaevolucao escapou pela boca e quebrou sua mandíbula. Desde entao, sopra nevascas sem parar.|Envolve as presas com a boca e as congela no mesmo instante. Mas, com a mandíbula deslocada, nao consegue comê-las.
895 Corta ao meio qualquer um que cruze seu caminho e segue voando sem parar.|A Megaevolucao intensifica sua brutalidade. Pode até atacar o Treinador que o criou. Ganhou o apelido de “lua crescente banhada em sangue”.
896 Esta forma resulta da uniao de um Metagross, um Metang e dois Beldum.|A Megaevolucao estimulou seu cérebro. Tornou-se um Pokémon implacável, capaz de tudo para garantir a vitória.
910 Shellos vive no mar e se farta de plancton. Quanto mais belo o oceano onde Shellos vive, mais viva é sua cor.|A cor varia de um Shellos para outro, ao que parece, por causa da alimentacao. Nao há grandes diferencas em suas capacidades.
911 Uma equipe de pesquisadores percorre os oceanos do mundo em busca de um Gastrodon de uma cor nunca vista.|Há experimentos em curso para descobrir o que acontece quando se cria um Gastrodon longe do mar onde nasceu.
913 O excesso de energia derreteu seus bracos e asas, transformando-os em foices gigantescas.|Enlouquece de raiva quando as asas de que tanto se orgulhava viram foices. Agita as foices sem controle e despedaca o solo.
914 As faixas pretas pelo corpo marcam os caminhos que suas auras e a energia da Megaevolucao percorreram ao se misturar.|Concentra as energias mentais para enfrentar os inimigos. A crueldade define seu estilo de luta.
1013 Acaba depressa com os inimigos usando as presas afiadas, mas nao consegue manter este corpo para sempre. Com o tempo, ele se desfaz.|Esta é a forma de Zygarde ao reunir cerca de 10% de suas células. Corre por terra a mais de 96 km/h.
1016 Zygarde assume esta forma para usar seu poder esmagador contra quem poe o ecossistema em risco.|Esta é a Forma 100% de Zygarde. Seu poder é suficiente para subjugar até Xerneas ou Yveltal.
1021 Este Oricorio bebeu néctar amarelo vivo. Sua danca alegre e vibrante derrete o coracao dos inimigos.|Esfrega as penas umas nas outras para gerar carga elétrica. Aproxima-se dos inimigos dancando e dá socos que causam choques.
1022 Este Oricorio relaxa balancando o corpo suavemente. Assim, aumenta a energia psíquica que depois dispara contra os inimigos.|Este Oricorio bebeu néctar rosa. O suave balanco de seus quadris derrete o coracao dos inimigos.
1023 Este Oricorio bebeu néctar roxo. Sua danca elegante e sedutora leva a mente e o coracao dos inimigos a outro mundo.|Com sua danca de sonho, invoca os mortos. Da maldade deles extrai o poder para amaldicoar seus inimigos.
1024 Quanto mais intimidador o adversário, mais seu sangue ferve. Ataca sem se importar com a própria seguranca.|Provoca o inimigo até que ele ataque, aguenta os golpes e revida com uma cabecada que esmaga os ossos do rival com a juba de pedra.
1025 Os fracos Wishiwashi formam um cardume para concentrar suas forcas. Juntos, tornam-se o demonio do mar, temido em toda parte.|Quando aparecem, até Gyarados foge. Se usam Revólver d'Água em conjunto, a forca do golpe supera a de Jato d'Água.
1028 Destruiu a própria máscara de controle. Agora, pode mudar de tipo ao se equipar com Memórias especiais.|Ao despertar, seu Sistema RKS é ativado. Com Memórias específicas, este Pokémon pode mudar de tipo e confundir os inimigos.
1051 Alimenta-se da poeira da atmosfera. A composicao dessa poeira determina a cor de seu núcleo.|Se o núcleo ficar exposto, logo morrerá. Talvez sobreviva se for colocado depressa numa Poké Bola.
1058 Depois de tanto trabalho para se disfarcar, seu pescoco quebrou. O que está lá dentro deve estar intacto, mas, mesmo assim, ele está triste.|Se o pescoco quebra ou o pano rasga durante um ataque, passa a noite inteira fazendo remendos.
1062 Esta bela forma mostra como era Magearna quando foi entregue de presente à filha de um rei há 500 anos.|Esta magnífica Magearna tem a mesma aparência de quando foi criada. Seus enfeites luxuosos agradaram à filha do rei.''')
