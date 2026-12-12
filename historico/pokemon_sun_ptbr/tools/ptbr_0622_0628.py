from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
for part in r'''622
0 O Deserto de Haina é um labirinto da natureza!\c\nMas dizem que dá pra achar o caminho prestando\nbastante atencao naquelas pilhas de pedras...\c\nAlguém me disse que a resposta é 2-1-4-3,\nmas o que será que isso quer dizer?
1 =Vocalizacao de Pokémon.
2 É morando num deserto como o de Haina\nque a gente aprende a dar valor a um oásis.\c\nE é conhecendo as fraquezas de cada tipo que\na gente aprende a dar valor a cada Pokémon.
3 =Vocalizacao de Pokémon.
4 Eia, Mudsdale! Avante!\c\nGosto de fazer de conta que sou aquele herói\nque eu adorava quando era crianca.
5 Pode apostar! Vou pescar todos os Pokémon\ndo tipo Água dos mares de Alola, um por um!
6 E-eu sinto um olhar cravado na minha nuca.\nEstou até com arrepios!
7 =Risada musical.
8 Qual é o problema, baixinho?\nDá pra ficar de guarda de cócoras também!
#623
0 A Liga Pokémon de Alola ainda está\nem construcao.
1 Entao você concluiu os quatro grandes testes.\nSiga em frente até a Liga Pokémon.
2 Boas-vindas à Liga Pokémon, Campeao!
3 Vila Tapu...\c\nA vila recebeu esse nome porque os tapu\napareceram aqui para proteger o Monte Lanakila,\r\nque chega tao perto do sol e da lua.\r\nMas, da vila, só restou o nome...
5 Ah... Aquele lugar abandonado?\c\nPois é. Pokémon do tipo Fantasma tomaram conta\nde lá. Quem entra nunca mais sai.
6 Tem gente que diz que Tapu Bulu destruiu o\nmercado num acesso de raiva. Nao foi bem assim.\c\nA culpa foi das próprias pessoas!\c\nO que esperavam que acontecesse ao abrir uma\nloja em terras sagradas para os tapu?
7 É o seu Megamercado Thrifty!\nEspaco de sobra e economia que dobra!
8 =Vocalizacao de Pokémon.
9 Aposto que se desse pra guardar seus tesouros\nna bolha de um Araquanid, eles estariam mais\r\nseguros lá do que em qualquer cofre do mundo...
10 Alola!\c\nVamos construir uma Liga incrível aqui.\nTrate de virar um Treinador incrível também!
11 Alola!\c\nNossos Pokémon de Montaria estao aqui pra\najudar a carregar os materiais pesados da obra.
#624
0 Este lugar velho é um local de teste.\c\nSó posso deixar você entrar com autorizacao\nda capita.
1 Este lugar velho é um local de teste.\c\nMe avisaram que talvez você viesse. Boa sorte!
2 Parabéns por passar no teste!\c\nSaber usar os Poderes Z deve ser uma das\nmaiores conquistas de um Treinador!
3 Sabia que uma vez eu vi um Pikachu que sabia\nusar o golpe Surfar?\c\nQueria surfar pelo menos metade do que aquele\nPikachu surfava!
4 =Vocalizacao de Pokémon.
5 =Vocalizacao de Pokémon.
6 =Vocalizacao de Pokémon.
#625
0 Sabe aquele sujeito de quimono que vive\njogando uma moeda pro alto?\c\nOuvi dizer que ele já foi um Treinador famoso\nna regiao de Unova.
1 Ultimamente tenho visto um sujeito estranho por\naqui, de quimono, todo espalhafatoso...\r\nMas agora nao estou vendo ele.
2 =Vocalizacao de Pokémon.
3 Aqueles capangas da Equipe Skull...\c\nEstao saindo de fininho de barco com os\nPokémon que roubaram dos outros!
5 Pegue muitos Pokémon e encha as Caixas do PC\npra desenvolver seu Poké Pelago!
6 =Vocalizacao de Pokémon.
#626
0 O Jato de Sharpedo é capaz até de quebrar\nrochas...\c\nQuem será que levaria a melhor se Tauros e\nSharpedo batessem de frente?
1 =Vocalizacao de Pokémon.
2 =Vocalizacao de Pokémon.
3 =Vocalizacao de Pokémon.
4 Nas pintas, meu Spinda ganha de lavada.\c\nEssas pintinhas claras espalhadas na pelagem...\nEu passaria o dia inteiro admirando!
5 Quer saber qual destes Spinda tem as pintas\nmais bonitas? Nem precisa dar voltas.\c\nÉ claro que é esse aqui da direita!\c\nOlhe só que cor intensa, que tom vivo!\nE a disposicao das pintas... É pura arte!
6 O néctar que faz Oricorio mudar de forma é\num pouco diferente em cada prado.\c\nComo será que um Oricorio ficaria se provasse\no néctar do Prado de Ula’ula?
7 =Vocalizacao de Pokémon.
#627
0 Pra falar a verdade, nao sou de briga.\c\nMas enquanto eu estiver na Equipe Skull,\nninguém vai comprar briga comigo, sacou?
1 =Vocalizacao de Pokémon.
2 Delegacia da Cidade de Po\n“Lembre-se, bons vizinhos sempre conversam!”
#628
0 Muita gente deixa cair coisas quando passa\npela Praia Isolada de Ula’ula.\c\nMande Stoutland procurar. Quem sabe você\nnao encontra verdadeiros tesouros?
1 Difícil achar um caminho mais acidentado.\nMas com o Galope de Mudsdale você passa fácil.'''.strip().split('\n#'):
    n,v=part.split('\n',1)
    entries(int(n),v,'story_text')
