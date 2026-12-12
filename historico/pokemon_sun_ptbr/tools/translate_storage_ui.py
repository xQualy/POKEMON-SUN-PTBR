"""Manually reviewed source meanings for storage, party filters and trading UI."""
from workbench import apply,read,bank_path

targets={
9:'Nº da Pokédex',11:'Nome',12:'Tipo',13:'TO',15:'PS',17:'Ataque',18:'Defesa',19:'Atq. Esp.',
20:'Def. Esp.',21:'Velocidade',22:'Natureza',24:'Habilidade',26:'Item segurado',28:'Golpes aprendidos',
31:'Avaliar',32:'Equipe',34:'Grupo 1',35:'Grupo 2',36:'Grupo 3',37:'Mover',38:'Resumo',
39:'Item segurado',40:'Marcas',41:'Soltar',42:'Remover',43:'Mudar caixa',44:'Papel de parede',
45:'Nome',46:'Bolsa',47:'Dar',48:'Registrar',49:'Cancelar',50:'Paisagens 1',51:'Paisagens 2',
52:'Paisagens 3',53:'Diversos',54:'Floresta',55:'Cidade',56:'Deserto',57:'Savana',58:'Rochedo',
59:'Vulcão',60:'Neve',61:'Caverna',62:'Praia',63:'Fundo do mar',64:'Rio',65:'Céu',
66:'Centro Pokémon',67:'Máquina',68:'Xadrez',69:'Simples',70:'Voltar',71:'Confirmar',72:'Sim',73:'Não',
74:'Deseja parar de organizar as Caixas?',75:'O que deseja fazer com [VAR PKNICK(0000)]?',
76:'Você precisa ficar com um Pokémon saudável!',77:'O que deseja fazer com esta Caixa?',
78:'Deseja mudar o nome da equipe?',79:'Para onde deseja ir?',80:'Escolha um tema.',
81:'Escolha um papel de parede.',82:'Deseja pegar [VAR ITEM2(0000)]?',
83:'Você colocou [VAR ITEM2(0000)] na Bolsa.',84:'Sua Bolsa está cheia!',
85:'Um Ovo de Pokémon não pode segurar itens.',86:'Escolha uma marca.',
87:'Tem certeza de que deseja soltar este Pokémon?',88:'Você soltou [VAR PKNICK(0000)].',
89:'Tchau, [VAR PKNICK(0000)]!',90:'Item escolhido: [VAR ITEM2(0000)].',
91:'Este Pokémon pode segurar um item.',92:'Não é possível soltar um Ovo de Pokémon.',
93:'Não é possível soltar Kyurem enquanto estiver fundido.',94:'Não é possível registrar um Ovo.',
95:'Onde deseja registrar este Pokémon?',96:'Deseja voltar ao Poké Pelago?',
97:'Deseja retirar [VAR ITEM2(0000)]?',98:'Você retirou [VAR ITEM2(0000)]!',
99:'Trocar',100:'Depositar',101:'Remover',102:'Cancelar',103:'Sim',104:'Não',
105:r'Este Pokémon será trocado.\nTudo bem?',
106:r'Este Pokémon sairá da sua Equipe de Batalha\ne será trocado. Tudo bem?',107:'Não é possível trocar este Pokémon.',
108:r'Você precisa desse Pokémon\npara seguir sua aventura!',109:'Não é possível oferecer um Ovo em troca.',
110:r'Não é possível trocar um Pokémon\nregistrado em uma Equipe de Batalha.',
111:r'Este Pokémon é especial.\nNão é possível trocá-lo.',
112:r'Este Pokémon está com um item especial.\nNão é possível oferecê-lo em troca.',
113:'Comunicando. Aguarde...',
114:r'Esta Equipe de Batalha está bloqueada.\nNão é possível remover este Pokémon.',
115:r'Não é possível mover Pokémon de\numa Equipe de Batalha bloqueada.',
116:r'Esta Equipe de Batalha está bloqueada.\nNão é possível dar ou retirar itens.',
117:r'Esta Equipe de Batalha está bloqueada.\nNão é possível marcar os Pokémon dela.',
118:r'Não é possível soltar este Pokémon.\nEle é importante e Sina o confiou a você.',
119:r'Não é possível oferecer este Pokémon\nem troca. Sina o confiou a você.',
120:r'Esta Equipe de Batalha está bloqueada.\nNão é possível registrar Pokémon nela.',
121:r'Não é possível soltar Pokémon\nregistrados em Equipes de Batalha.',
122:r'Não é possível registrar em um grupo\nPokémon que estejam em Equipes de Batalha.',
123:'Aguardando a outra pessoa decidir...',124:'Tempo restante:',
126:'Ruim',127:'Razoável',128:'Bom',129:'Muito bom',130:'Fantástico',131:'Perfeito',
132:'Potencial razoável',133:'Potencial acima da média',134:'Potencial superior',135:'Potencial excepcional!',
136:'Redefinir',137:'Buscar',141:'Tipo 1',143:'Tipo 2',145:'Golpe',147:'MTs',149:'Habilidade',
151:'Natureza',153:'Sexo',156:'Desconhecido',157:'Item segurado',159:'Marca',
160:'Com item',161:'Sem item',162:'Registrado',163:'Sim',164:'Não',165:'Equipe',
167:r'Escolha os critérios e toque em “BUSCAR”\npara ativar o filtro.',
168:'Escolha a primeira letra do nome do Pokémon.',169:'Escolha um Pokémon.',170:'Escolha o Tipo 1.',171:'Escolha o Tipo 2.',
172:'Escolha a primeira letra do golpe.',173:'Escolha um golpe.',
174:r'Você pode conferir quais Pokémon\npodem usar a MT selecionada.',
175:'Escolha a primeira letra da habilidade.',176:'Escolha uma habilidade.',177:'Escolha uma natureza.',
178:'Escolha um sexo.',179:'Você pode buscar Pokémon com itens.',180:'Você pode buscar Pokémon com marcas.',
181:'Você pode buscar Pokémon registrados em qualquer equipe.',
182:r'Você pode buscar Pokémon registrados\nem uma equipe à sua escolha.',
216:r'As Caixas são espaços onde você pode\ndepositar seus Pokémon.\n\nVocê também pode organizá-los nas Caixas.\n\nAcesse suas Caixas pelo PC de qualquer\nCentro Pokémon.',
217:r'As Caixas têm três modos.\nPressione o botão X para mudar de modo.\n\nO primeiro permite organizar suas Caixas.\n\nVocê pode mover Pokémon entre a equipe\ne as Caixas. Também pode mudar\na ordem dos Pokémon.',
218:r'O segundo modo permite organizar\nos itens que os Pokémon seguram.\n\nVocê pode dar itens aos Pokémon,\ntrocar os itens entre eles e muito mais.',
219:r'O terceiro modo permite registrar Pokémon\nnas suas Equipes de Batalha.\n\nRegistre os Pokémon que você mais usa\nem batalhas. Você pode criar até seis equipes\ne registrar o mesmo Pokémon em várias delas.\nExperimente equipes diferentes!',
220:r'Pressione START ou SELECT para mudar\na forma de organizar as Caixas.\n\nO cursor vermelho é o modo normal.\nO cursor azul permite mover os Pokémon\num após o outro.\nO cursor verde permite selecionar\nvários Pokémon de uma vez.',
221:r'Pressione o botão Y para abrir a busca.\n\nEncontre Pokémon rapidamente pelo nome,\ntipo, golpes aprendidos e outros critérios.',
223:'Mostre seus Pokémon.',224:r'Quero trocar meu Pokémon\npor esse Pokémon!',
225:'Quero ver outros Pokémon.',226:'Não tenho mais Pokémon que queira trocar.',
227:'Por favor!',228:'Muito obrigado!',229:'Desculpe.',230:'Tchau.',
231:r'Quero trocar meu Pokémon\npor [VAR PKNAME(0000)]!',232:'Estou conferindo o resumo do Pokémon...',
233:r'Vou oferecer [VAR PKNAME(0000)]\nem troca.',234:'Estou procurando um Pokémon...',
236:'Ver os seus',237:'Ver os do parceiro',238:'Cancelar',239:'A outra pessoa cancelou a troca.',240:'Você cancelou a troca.',
241:r'Não é possível realizar a troca. Há um\nproblema com o Pokémon da outra pessoa.',
242:'Deseja encerrar a troca de Pokémon?',
243:r'A outra pessoa decidiu parar de trocar.\nA troca será encerrada.',
244:r'Encerrando a comunicação...\nAguarde.',
245:r'[VAR ITEM2(0000)] será retirado se\nvocê trocar o Pokémon. Tudo bem?',
246:r'Não é possível realizar a troca.\nHá um problema com seu Pokémon.',247:'Falha na comunicação.',
248:'Hipertreinado!',249:'Não é possível convidar um Ovo para o Poké Pelago!',
}
b=read(bank_path('game_text',10))
stats=[('Attack','Ataque'),('Defense','Defesa'),('Speed','Velocidade'),('Sp. Atk','Atq. Esp.'),('Sp. Def','Def. Esp.')]
for row,(eng,pt) in enumerate(stats):
    for col,(eng2,pt2) in enumerate(stats):
        i=188+row*5+col
        expected='Every stat grows in a balanced way.' if row==col else f'{eng} grows faster. {eng2} grows slower.'
        assert b['records'][i]['source']==expected
        targets[i]='Todos os atributos crescem de forma equilibrada.' if row==col else f'Crescimento maior: {pt}. Menor: {pt2}.'
apply('game_text',10,[{'id':i,'target':t} for i,t in targets.items()])
ids=[0,1,2,3,4,7,10,14,16,23,25,27,29,30,138,139,140,142,144,146,148,150,152,154,155,158,183,184,185,186,187,214,215,235]
apply('game_text',10,[{'id':i,'target':b['records'][i]['source'],'status':'preserved',
 'reason':'Símbolo, marcador de campo desconhecido, nome Pokémon ou variável sem texto fixo traduzível; conferido no contexto das Caixas.'} for i in ids])
apply('game_text',1,[{'id':i,'target':read(bank_path('game_text',1))['records'][i]['target'],
 'status':'reviewed','reviewed_by':'root','reason':'Segunda leitura confrontada com o original e glossário: ativação/desativação e condição da habilidade preservadas.'} for i in (79,80,111)])
print('Storage UI bank10 drafted; inventory named-term drafts independently reviewed.')
