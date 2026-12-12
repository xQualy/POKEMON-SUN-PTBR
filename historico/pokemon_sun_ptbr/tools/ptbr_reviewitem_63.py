from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
rs=read(bank_path('game_text',35))['records']
fix={int(line.split(' ',1)[0]):line.split(' ',1)[1] for line in r'''80 Pedra que faz certas espécies de Pokémon\nevoluir. Arde em vermelho como o sol poente.
81 Pedra que faz certas espécies de Pokémon\nevoluir. É negra como o céu à noite.
82 Pedra que faz certas espécies de Pokémon\nevoluir. Seu centro é laranja como fogo.
83 Pedra que faz certas espécies de Pokémon\nevoluir. Traz o desenho nítido de um raio.
84 Pedra que faz certas espécies de Pokémon\nevoluir. Tem o azul de um lago de água pura.
85 Pedra que faz certas espécies de Pokémon\nevoluir. O desenho de folha é inconfundível.
88 Pérola pequena com um belo brilho prateado.\nAs lojas pagam pouco por ela.
89 Pérola grande com um belo brilho prateado.\nAs lojas pagam bem por ela.
99 Fóssil de um Pokémon marinho pré-histórico.\nParece parte da raiz de uma planta.
107 Pedra que faz certas espécies de Pokémon\nevoluir. Emite uma luz ofuscante.
108 Pedra que faz certas espécies de Pokémon\nevoluir. Abriga sombras muito escuras.
109 Pedra que faz certas espécies de Pokémon\nevoluir. Cintila como um olho reluzente.
110 Pedra que faz certas espécies de Pokémon\nevoluir. É redonda como um Ovo Pokémon.
111 Item essencial para impedir que uma torre\nde pedra desabe. De vez em quando,\né possível ouvir vozes vindas dele.
112 Orbe luminoso que aumenta o poder dos golpes\nde Dragao e Fantasma enquanto Giratina o segura.'''.splitlines()}
pairs={}
for r in rs[63:116]:
 if r['status']=='translated':pairs[(r['source'],r['target'])]=fix.get(r['id'],r['target'])
for r in rs:
 if r['status']=='translated' and (r['source'],r['target']) in pairs:fix[r['id']]=pairs[r['source'],r['target']]
approve(35,fix,'Comparacao bilíngue de descricoes de itens e duplicatas, incluindo intensidade, chance, condicoes, duracao e alcance.',ids=set(fix))
