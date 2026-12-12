from story_batch import put
from workbench import read,bank_path
texts={
196:r'As melhorias na Ilha da Fartura terminaram![VAR BE05(0006)]\c\nAgora está perfeita!\nNao consigo imaginar como melhorar mais![VAR 0114(002F)]',
206:r'O pé de Pokéfeijao cresceu, entao\nagora deve dar mais Pokéfeijoes!\c\nAposto que mais Pokémon selvagens\nserao atraídos pelos frutos dele.\c\nOs Pokémon parecem animados!\nContinue assim![VAR 0114(002F)]',
207:r'Esse pé de Pokéfeijao está impressionante.\nAposto que agora dará ainda mais Pokéfeijoes!\c\nE ainda mais Pokémon selvagens virao\nbrincar e admirar o pé também!\c\nSeus Pokémon também parecem curiosos.\nObrigado por ajudar a melhorar o Poké Pelago![VAR 0114(002F)]',
208:r'Pronto! O que acha?\nEsta é a Ilha da Fartura!\c\nUsei aquela parte plana do terreno\npara fazer um campo de plantio de Frutas.\c\nAgora seus Pokémon podem se divertir\ncuidando das árvores e colhendo Frutas![VAR 0114(002F)]',
209:r'Gracas ao trabalho duro dos seus Pokémon,\nconseguimos ampliar os campos de Frutas!\c\nAgora dá para cultivar até 12 tipos\ndiferentes de Frutas por vez.\c\nTambém deve ser mais fácil regar as mudas,\nentao aposto que a colheita vai aumentar!\c\nSeus Pokémon parecem adorar o novo campo.\nContinue assim![VAR 0114(002F)]',
210:r'Agora a Ilha da Fartura está toda\ncoberta de campos de Frutas!\c\nVocê pode plantar e cultivar até\n18 tipos diferentes de Frutas.\c\nE ficou ainda mais fácil regar as mudas,\nentao a colheita deve aumentar ainda mais!\c\nObrigado por ajudar o Poké Pelago a crescer![VAR 0114(002F)]',
211:r'Pronto! O que acha?\nEsta é a Ilha da Aventura!\c\nHá uma grande caverna nesta ilha.\nAgora seus Pokémon podem explorá-la e se aventurar.[VAR 0114(002F)]',
212:r'Escavamos mais e abrimos novos\ncaminhos pela caverna!\c\nSeus Pokémon podem achar pedras raras\nse explorarem o novo caminho.\c\nEles parecem animados para uma aventura!\nContinue assim![VAR 0114(002F)]',
213:r'Agora há mais caminhos na caverna!\nSeus Pokémon podem explorar\r\nas profundezas da ilha!\c\nEles podem achar verdadeiros tesouros por lá!\c\nSeus Pokémon parecem loucos para explorar!\nObrigado por ajudar a desenvolver o Poké Pelago![VAR 0114(002F)]',
214:r'Pronto! O que me diz?\nEsta é a Ilha do Treino!\c\nTem troncos e outras coisas para escalar,\ne uma área de areia para brincar e se exercitar.\c\nAgora seus Pokémon podem ficar\nmais fortes enquanto se divertem![VAR 0114(002F)]',
215:r'Temos novos aparelhos\npara seus Pokémon brincarem!\c\nAgora você pode convidar até 12 Pokémon\npara brincar aqui ao mesmo tempo.\c\nAposto que seus Pokémon vao adorar!\nContinue assim![VAR 0114(002F)]',
216:r'Usamos a madeira trazida pelo mar e enterrada\nna praia para fazer ainda mais aparelhos!\c\nAgora até 18 Pokémon podem brincar\nao mesmo tempo nos aparelhos daqui.\c\nTenho certeza de que seus Pokémon vao adorar!\nObrigado pela ajuda no desenvolvimento do Poké Pelago![VAR 0114(002F)]',
217:r'Pronto! O que acha?\nEsta é a Ilha do Descanso!\c\nUsei a água quente que brota debaixo\nda ilha para fazer uma fonte termal!\c\nSeus Pokémon poderao relaxar\ne ficar bem à vontade aqui.[VAR 0114(002F)]',
218:r'Adicionamos outra piscina termal à ilha!\c\nAgora até 12 Pokémon podem entrar\nnas piscinas ao mesmo tempo.\c\nE a fonte de onde vem a água também\naumentou. Aposto que seus Pokémon vao\r\nrelaxar ainda mais com tanta água.\c\nSeus Pokémon parecem bem à vontade!\nContinue assim![VAR 0114(002F)]',
219:r'Agora a Ilha do Descanso está toda\ncoberta de piscinas termais!\c\nAté 18 Pokémon podem ficar\nnas piscinas ao mesmo tempo.\c\nA fonte de onde vem a água agora está\nmagnífica. Eu diria que seus Pokémon\r\nvao relaxar num instante!\c\nSeus Pokémon parecem bem à vontade!\nObrigado por ajudar a desenvolver o Poké Pelago![VAR 0114(002F)]',
220:r'Isso mesmo! Se quiser plantar Frutas,\ntoque na placa e me avise!\c\nSeus Pokémon parecem bem felizes.\nContinue assim![VAR 0114(002F)]',
221:r'Isso mesmo! Se quiser que seus Pokémon\nexplorem um caminho da caverna,\r\ntoque na placa e me avise!\c\nE, se acharem algo enquanto exploram,\nvou pedir para deixarem naquela caixa\r\nde tesouros no meio da ilha.\c\nSeus Pokémon parecem loucos para sair!\nContinue assim![VAR 0114(002F)]',
222:r'Isso mesmo! Olhe aquela placa para\nescolher quais Pokémon vai convidar\r\npara brincar aqui na Ilha do Treino!\c\nTambém preparei bebidas especiais para\nos Pokémon que brincam na Ilha do Treino.\c\nÉ um agrado meu para quem se esforca!\c\nEscolha também qual bebida quer\ndar aos seus Pokémon quando decidir\r\nquem vai chamar para brincar.\c\nSeus Pokémon vao adorar!\nContinue assim![VAR 0114(002F)]',
223:r'Isso mesmo! Olhe aquela placa para\nme dizer quais Pokémon vai mandar\r\nrelaxar aqui na Ilha do Descanso!\c\nSeus Pokémon vao se sentir em casa!\nContinue assim![VAR 0114(002F)]',
224:r'Boas-vindas!\nVocê chegou ao Poké Pelago!\c\nEstas ilhas desabitadas existem apenas\npara a diversao dos Pokémon.\c\nHum? Espere um pouco!\c\nParece que você nao tem nenhum Pokémon\nnas Caixas do seu PC, nao é?\c\nO Poké Pelago é um resort para divertir\nos Pokémon que você deposita nas Caixas do PC.\c\nQue tal colocar alguns Pokémon nas Caixas\ne depois nos visitar de novo?',
225:r'Parece que você já tem mais de 30 Pokémon\nnas Caixas do seu PC!\c\nEntao vai precisar de mais Pokéfeijoes.\nAcho que também preciso trabalhar mais![VAR 0114(002F)]',
226:r'Parece que você já tem mais de 90 Pokémon\nnas Caixas do seu PC!\c\nEntao vai precisar de muitos Pokéfeijoes!\nAcho que também preciso trabalhar mais![VAR 0114(002F)]',
227:r'Parece que você já tem mais de 150 Pokémon\nnas Caixas do seu PC!\c\nVai precisar de pilhas de Pokéfeijoes!\nAcho que também preciso trabalhar mais![VAR 0114(002F)]',
228:r'Oh? Suas Caixas estao ficando meio\nsolitárias com tao poucos Pokémon.\c\nEu adoraria ver uns 30 Pokémon\nbem acomodados nelas![VAR 0114(002F)]',
229:r'Oh? Suas Caixas estao ficando meio\nsolitárias com tao poucos Pokémon.\c\nEu adoraria ver uns 90 Pokémon\nbem acomodados nelas![VAR 0114(002F)]',
230:r'Oh? Suas Caixas estao ficando meio\nsolitárias com tao poucos Pokémon.\c\nEu adoraria ver uns 150 Pokémon\nbem acomodados nelas![VAR 0114(002F)]',
231:r'Boas-vindas!\nVocê chegou ao Poké Pelago!\c\nEstas ilhas desabitadas existem apenas\npara a diversao dos Pokémon que você\r\ndeposita nas Caixas do seu PC.\c\nHum? Espere um pouco!\c\nParece que você nao tem nenhum Pokémon\nnas Caixas do seu PC, nao é?\c\nQue tal capturar vários Pokémon\ne colocar alguns nas Caixas do PC\r\nantes de nos visitar de novo?[VAR 0114(002F)]',
232:r'Você tem tudo de que precisa para desenvolver\numa ilha do Poké Pelago! Sabia disso?\c\nPasse na minha Cabana da Jangada para ver![VAR 0114(002F)]',
233:r'[VAR TRNAME(0000)]!\c\nConseguimos! O Poké Pelago chegou\nà sua forma final, perfeita!\c\nE tudo gracas a você, [VAR TRNAME(0000)]!\nMuito obrigado!\c\nSei que nao é muito, mas espero\nque aceite como sinal da minha gratidao![VAR 0114(002F)]',
234:'[VAR BE05(0002)]Você obteve 10 Pokéfeijoes Arco-Iris![VAR BE05(0003)][VAR 0114(002F)]',
235:r'Espero que você e seus Pokémon\ncontinuem aproveitando muito o Poké Pelago!',
236:r'Oh! Essa será sua primeira Garrafa de Pokéfeijoes?\c\nSim, uma Garrafa de Pokéfeijoes é isso mesmo:\numa garrafa cheia de Pokéfeijoes.\c\nÀs vezes, Garrafas de Pokéfeijoes chegam\nlevadas pelo mar à praia destas ilhas.\c\nDevem ter sido soltas por alguém\nneste mundo enorme, todo conectado\r\npelos grandes oceanos!\c\nAs pessoas soltam essas garrafas esperando\nque tragam um pouco de felicidade\r\na quem encontrar uma!\c\nÉ uma ideia bem romântica, nao acha?\nE eu acho ótima![VAR 0114(002F)]',
237:r'Se você faz outra pessoa feliz,\ntalvez algo bom aconteca a você também!\c\nPor isso, é sempre bom fazer algo gentil,\ncomo soltar uma Garrafa de Pokéfeijoes no mar.\c\nMas só pode soltar uma Garrafa\nde Pokéfeijoes por dia, sinto muito.\c\nFelicidade comprada muito fácil\npode acabar trazendo infelicidade![VAR 0114(002F)]',
238:r'Há variedades especiais de Pokéfeijoes:\nos Estampados e os Arco-Iris.\c\nCom sorte, às vezes você pode achar\nesses Pokéfeijoes raros na Ilha dos Feijoes.\c\nSao deliciosos, e seus Pokémon\nvao adorar se você der um para eles![VAR 0114(002F)]',
239:r'Na verdade...vou contar um segredinho.\nOs Pokéfeijoes Estampados e Arco-Iris\r\ntambém estao entre minhas comidas favoritas!\c\nTêm um sabor delicioso\ne a textura perfeita.\r\nDepois que comeco a comer, nao consigo parar!\c\n... ... ...\c\nEi, nao me olhe assim, por favor...\c\nFaz muito tempo que cuido do Poké Pelago,\ne é muito difícil largar\r\num costume desses![VAR 0114(002F)]',
240:r'Certo!\nEntao vamos trocar Pokéfeijoes![VAR 0114(002F)]',
242:r'Entao você vai ajudar! Obrigado, obrigado.\nAgora que está decidido...\c\nMuito bem! Há cinco ilhas ao todo\npara desenvolver aqui no Poké Pelago!\c\nCada uma exige uma quantidade diferente\nde Pokémon nas suas Caixas e de\r\nPokéfeijoes Comuns nas suas reservas![VAR 0114(002F)]',
243:r'Confira no resumo o que é preciso\npara desenvolver cada ilha, certo?\c\nMuito bem! Se entendeu tudo, é só dizer\nqual ilha quer desenvolver agora![VAR 0114(002F)]',
244:r'Enfim, nao precisa se preocupar\ncom minha dieta. Só precisa saber isto:\c\nDou três Pokéfeijoes Comuns por\ncada Pokéfeijao Estampado que oferecer.\r\nE sete Pokéfeijoes Comuns por cada Arco-Iris!\c\nEntao, que tal uma troca?[VAR 0114(002F)]',
245:r'Parece que nao há mais espaco\npara plantar Frutas nesse campo!\c\nQue tal colher algumas Frutas maduras\ne abrir um pouco de espaco para plantar?[VAR 0114(002F)]',
246:r'Conseguimos! É o Poké Pelago perfeito\ncom que sempre sonhei! Você conseguiu!\c\nIsso!\nÉ fantástico!\c\nE tudo gracas a você, [VAR TRNAME(0000)]!\nMuito obrigado!\c\nEu diria que agora o Poké Pelago\npertence a você e aos seus Pokémon!\c\nEspero que continuem aproveitando muito![VAR 0114(002F)]',
247:r'Parece que ainda vai demorar muito\npara este Ovo eclodir.[VAR 0114(002F)]',
248:r'Parece que você tem muitos Pokéfeijoes Comuns.\nVamos trocar quando suas reservas diminuírem.[VAR 0114(002F)]',
249:r'Você chegou na hora certa!\nEste Ovo parece pronto para eclodir a qualquer hora![VAR 0114(002F)]',
250:r'Coloque alguns Pokéfeijoes\ndepois de plantar algumas Frutas![VAR 0114(002F)]',
251:'A Garrafa de Pokéfeijoes foi solta no mar![VAR 0114(002F)]',
252:'Quer sair do Poké Pelago?[VAR 0114(002F)]',
253:r'Certo!\nEntao volte logo![VAR 0114(002F)]',
259:'[VAR PKNAME(0000)] entrou numa Pokébola![VAR 0114(002F)]',
}
bank=read(bank_path('story_text',371))
for en,pt,base in [('Isle Aphun','Ilha da Aventura',197),('Isle Evelup','Ilha do Treino',200),('Isle Avue','Ilha do Descanso',203)]:
    for i in (base,base+1,base+2):
        full=(i==base+2)
        src=f'The {en} renovations are complete![VAR BE05(0006)]'+(r'\c\nIt’s perfect now!\nI can’t imagine any way to improve it further!' if full else '')+'[VAR 0114(002F)]'
        assert bank['records'][i]['source']==src
        texts[i]=f'As melhorias na {pt} terminaram![VAR BE05(0006)]'+(r'\c\nAgora está perfeita!\nNao consigo imaginar como melhorar mais!' if full else '')+'[VAR 0114(002F)]'
for i,(en,pt) in enumerate([('Isle Abeens','Ilha dos Feijoes'),('Isle Aplenny','Ilha da Fartura'),('Isle Aphun','Ilha da Aventura'),('Isle Evelup','Ilha do Treino'),('Isle Avue','Ilha do Descanso')],254):
    assert bank['records'][i]['source']==r'Looks like you should be able to develop the\n'+en+r' now!\c\nI’ll be waiting for you in the Raft Hut![VAR 0114(002F)]'
    texts[i]=r'Parece que agora você já pode desenvolver\na '+pt+r'!\c\nEspero você na Cabana da Jangada![VAR 0114(002F)]'
put(371,texts)
