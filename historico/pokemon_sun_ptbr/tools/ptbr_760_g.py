from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
entries(760,r'''
801,802 Com quem costumo fazer amizade?\c\nDeixe eu ver...
803,804 Quer saber qual é o meu lugar na família?\c\nDeixe eu ver...
805,806 Quer saber o que procuro numa pessoa?\c\nDeixe eu ver...
807,808 O que eu faria se soubesse de um segredo?\nDeixe eu ver...
809,810 O que faco no meu tempo livre?\c\nDeixe eu ver...
811,812 =Pausa de diálogo.
813,814 Deixe eu mostrar o tamanho da minha decepcao.
815,816 =
817,818 Boa sorte!
819,820 =
821,822 =
823,824 Impressionante!
825,826 Olhe com mais atencao!
827,828 Que pena!
829,830 Estude mais um pouco!
831,832 Tenho vergonha.
833 Gosto do meu rosto do jeito que é.
834 Gosto do meu rosto sem maquiagem.
835,836 Uau!\c\nVocê e Machamp formam a dupla perfeita!\nQue inveja!
837,838 Ah!\c\nVocê e Machamp ainda têm muito pela frente.\c\nTreinem bastante pra ficar ainda mais fortes!
839,840 Estou jogando em japonês!
841,842 Estou jogando em inglês!
843,844 Estou jogando em francês!
845,846 Estou jogando em italiano!
847,848 Estou jogando em alemao!
849,850 Estou jogando em espanhol!
851,852 Estou jogando em coreano!
853,854 Estou jogando em chinês simplificado!
855,856 Estou jogando em chinês tradicional!
857,858 @, sou seu fa.
859,860 Esse estilo é criacao minha.
861,862 Entendo de @!
863,864 Também uso pelo menos uma peca que\nnao é da cor @.
865,866 Batalha Inversa!
867,868 Que tipo de golpe usaria contra um Pokémon\ndos tipos @@ e @?
869,870 Apareceu um Pokémon do tipo @@!\nQue tipo de golpe você usa?
871,872 É supereficaz!
873,874 Nao é muito eficaz...
875,876 Nao teve efeito...
877,878 O efeito parece normal.
879,880 @ fugiu!
881 Meu Pokémon favorito, @, é\ndo tipo @.\c\nGosto do tipo @.
882 Meu Pokémon favorito, @, é\ndo tipo @.\c\nGosto do tipo @.
883,884 Meu Pokémon favorito, @, é\ndos tipos @ e @.\c\nGosto do tipo @!
885,886 Meu Pokémon favorito, @, é\ndo tipo @.\c\nNao gosto muito do tipo @.
887,888 Meu Pokémon favorito, @, é\ndos tipos @ e @.\c\nNao gosto muito do tipo @.
889 Este é um lugar secreto onde dá pra brincar\nusando os recursos de comunicacao.\c\nAgora mesmo está rolando um festival pra\nreunir os Treinadores.\c\nA gente precisa de alguém pra receber\no pessoal que vem se divertir aqui.@
890 ...\c\nVocê tem cara de quem vai jogar bastante\nusando os recursos de comunicacao!\c\nTem uma coisa que você pode fazer por mim!\c\nMe ajude a animar este festival!@
891,907 Beleza! Valeu!@
892 Bom, já vou precisar da sua ajuda!\c\nAcabou de chegar alguém pra brincar, né?\nVá lá bater um papo!@
893,908 Como ééé?\c\nSó você pode fazer isso.\c\nVou ter que perguntar de novo, entao\nme dê uma resposta, tá?@
894 Acabou de chegar alguém pra brincar, né?\nVá lá bater um papo!\c\nDepois volte aqui.@
895 Você arrasou!\c\nQuando você atende ao pedido de alguém que\nveio se divertir, a pessoa te dá Moedas Festival\r\ncomo agradecimento.\c\nÀs vezes chamamos as Moedas Festival de MF.\nGuarde bem essa sigla!\c\nDá pra usar MF nos estabelecimentos\nda Praca Festival.@
896 Ah, é mesmo!\c\nPreciso te contar sobre os estabelecimentos\nda Praca Festival!@
897 Na @lotérica@, você pode ganhar um premio\nincrível se tirar a sorte grande.@
898 No @pula-pula@, seu Pokémon treina\nenquanto brinca.@
899 Na @tinturaria@, dá pra mudar a cor\ndas suas roupas.@
900 Na @barraca de comida@, seu Pokémon pode\ncomer delícias que o ajudam a crescer rápido.@
901 Na @loja de variedades@, você consegue\nitens por um bom preco.@
902 Na @casa mal-assombrada@, você ganha itens\nse seu Pokémon chegar até o fim.@
903 Na @tenda da sorte@, dá pra descobrir\nqual é a sua sorte do dia.@
904 E ainda tem um monte de outros lugares\npra você conhecer. Pode ir se animando!@
905 Este é um lugar secreto que você pode visitar\nusando os recursos de comunicacao.\c\nEstamos fazendo um festival para os\nTreinadores que vieram por esses recursos\r\nse conhecerem e baterem papo.\c\nA gente precisa de alguém pra receber os\nTreinadores que vêm se divertir aqui.@
906 Você pode me fazer um favor? Dê uma mao!\nMe ajude a animar este festival!@
909 Chegou mais gente pra se divertir.\c\nAtenda aos pedidos do pessoal pra ganhar\nMoedas Festival!@
910 Você arrasou!\c\nJuntar muitas Moedas Festival é sinal de que\nvocê animou a festa e garantiu a diversao\r\ndos visitantes. É assim que sua Praca Festival\r\nsobe de nível!\c\n...Ah, é mesmo!\c\nAqui vai uma recompensa por ter feito\na Praca subir de nível.@
911 Vamos abrir um estabelecimento nesta vaga!\nQuem vai cuidar dele é @@!\c\nÉ do tipo @\ne se chama @.@
912 Sempre que sua Praca Festival subir de nível,\nvou te dar uma recompensa legal.\c\nAtenda aos pedidos e junte muitas\nMoedas Festival!@
913 Ah, sim! Dentro do castelo tem uma equipe\nque pode te ajudar.\r\nPasse lá depois!@
914 E, pra terminar, uma coisa importante.\c\nNa Praca Festival, você se conecta a outros\njogadores pela comunicacao sem fio local\r\nou pela internet.\c\nVou deixar tudo pronto. Experimente!\c\nDesculpe, tenho uma coisa pra fazer agora.\nA Praca Festival está nas suas maos!@
915 Agora você pode usar o menu da tela inferior!
916 Experimente batalhar ou fazer uma troca!\c\nQuando quiser sair da Praca Festival, aperte\no Botao X ou toque no @botao Voltar@ na\r\ntela inferior!
917,918,919,920 Boas-vindas!\nAinda nao abrimos.\c\nVolte depois de falar com Sophocles.
921 Vim porque soube que tem um festival aqui\ne que está cheio de Treinadores.\c\nÉ você que está organizando tudo, né?\c\nSabe o que fazer quando vir visitantes?
922 Era isso mesmo que eu esperava de você.\nAceite isto como agradecimento.
923 É fácil. É só fazer o que acabou de fazer.\c\nConverse com os visitantes e responda às\nperguntas ou aos comentários deles.\c\nEles vao te dar algo em agradecimento.\nAssim, ó. Pode pegar.
924 Converse com os visitantes.\nConto com você pra animar o festival!
925 Sabe como achar quem está querendo\ncontar uma história pra você?
926 Impressionante.\nAceite isto como agradecimento.
927,931 Como é que é?\nPense bem e tente de novo.
928 Quando chegar perto dos visitantes, vai\nperceber que estao cochichando.\c\nPreste atencao nos cochichos pra descobrir\nquem tem um favor pra pedir.
929 Sabe como convidar pessoas pra sua\nPraca Festival?
930 Muito bem.\nAceite isto como agradecimento.
932 Jogue bastante usando os recursos de\ncomunicacao pra convidar muita gente!\c\nQuem está por perto vem pela comunicacao\nsem fio local, e quem está longe vem\r\npela internet.
933 @ entrou com a maior empolgacao.\c\n...\c\n*boing boing*\c\n*boing boing*\c\n*boing boing*\c\n@ se divertiu pra valer!
935 Se falar com ela, você vai poder participar\nde missoes.\c\nNas missoes, dá pra se divertir em grupo\nusando os recursos de comunicacao.\c\nPra saber mais, fale com ela.@
936 Até mais!\c\nEspero que você anime ainda mais a\nPraca Festival com as missoes!@
937 Agora você pode participar de missoes!
938 Fale com a equipe em frente ao castelo!\c\nVocê também pode participar de missoes com\noutras pessoas pelos recursos de comunicacao!
939,940 Me leve a um lugar onde meu Pokémon\npossa brincar!
941 Deu pra imaginar como é?@
942 *pá pá pá*\n*pá pá pá*\c\n*pá pá pá*\n*pá pá pá*
943 A ordem das lojas de @\nmudou!
945,946 Quer ouvir um pouco sobre a minha\nPraca Festival?
947,948 Minha Praca Festival está no nível @.\c\nOs estabelecimentos que tenho agora sao...
949,950 =
951,952 O que achou?\nSao demais, né?
953,954 Valeu!\n@
955,956 Como é que é?\n@
957,958 ...\c\n@, nao era bem isso!\c\nNeste momento, me sinto assim...\n@
959 @ está no castelo.\nVamos lá!
960 @{Tem|Tem} @ pessoa@{|s} que quer@{|em} conversar.\nVá falar com @{ela|elas}!
961 Quer salvar o jogo?
962 Salvando sua aventura...\nNao desligue o console.
963 Jogo salvo!
964 Nao foi possível salvar o jogo.
965 Ouvir os cochichos
966 @ subiu sete níveis!
967 @ subiu nove níveis!
968 O atributo base de @\nque caiu para zero foi @.\c\nMas a amizade aumentou muito.
''','story_text')
