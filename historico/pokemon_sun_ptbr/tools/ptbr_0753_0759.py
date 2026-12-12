from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
put(753,{0:r'Ahh...\c\nAcesso restrito ao pessoal indispensável\npara o funcionamento desta área.\c\nRepito...\c\nAcesso restrito ao pessoal indispensável\npara o funcionamento desta área.\c\nSó me deixam dizer isso. Já estou pegando\nraiva de quem vem falar comigo!'})
intro=r'Este é o blog de F, chefe de uma filial\nna regiao de Alola.\c\nTítulo: '
titles=['Apresentacao','Várias tarefas ao mesmo tempo','Prevencao de riscos','Retocando a verdade']
ids=[2,5,7,11,18,44]
t={0:r'Tem algo aberto na tela.\nQuer dar uma olhada?',5:'Cancelar',10:r'Há arquivos apagados que parecem suspeitos.\nQuer dar uma olhada?',17:'Sair',24:'O que voce quer ver?'}
for i,title in enumerate(titles):t[i+1]=title
for i,v in enumerate([
r'Caros leitores, querem ter sucesso?\nEntao permitam que eu me apresente.\c\nMeu nome é F. Sou um homem de elite que\nvenceu na vida por mérito próprio.\c\nAqui no meu blog, vou mostrar a voces\no caminho do sucesso.',
r'No momento, desenvolvo um tipo especial de\nbola, projeto que herdei de meu antecessor,\r\nao mesmo tempo que conduzo outro projeto.\c\nMinha capacidade de fazer várias coisas ao\nmesmo tempo impressiona e motiva minha equipe.\c\nExibir os próprios talentos é uma forma de\ntreinar seus subordinados durante o expediente.',
r'Certa vez, me aventurei a tocar um projeto\nsem informar minha superiora.\c\nDesenvolvi um dispositivo para conter uma\nforma de vida perigosa, caso fosse preciso.\c\nMandei fabricar o dispositivo por precaucao,\npara me proteger. Mas, para o bem ou para\r\no mal, o caso veio a público.\c\nÉ sempre essencial avaliar os riscos\nantes de agir.',
r'Familiares da minha superiora roubaram\nos resultados da nossa pesquisa e fugiram.\c\nContudo, decidi que jamais daria ao caso\numa dimensao maior do que ele merece.\c\nNo fim, só vou levar uma bronca pelos meus\nerros. E é claro que minha superiora também\r\ndesaprova a atitude da família.\c\nPara proteger seu cargo, esteja sempre pronto\na dar uns retoques na verdade se for preciso.\r\nNao é exagero dizer que essa habilidade\r\né vital para o sucesso.']):
    t[i+6]=intro+titles[i]+r'\c\n'+v
for i,v in enumerate([
r'Forma de vida de combate contra UCs,\nBK (Beast Killer, exterminador de feras)\c\nA presidente aprovou a proposta de orcamento\npara este projeto de desenvolvimento.\r\nO projeto será executado.',
r'Coletamos material para o projeto na\nBiblioteca de Canalave, na regiao de Sinnoh.\c\nEstamos definindo as especificacoes do\nprograma de mudanca de tipo, conhecido como\r\nSistema RKS.\c\nTambém está em andamento a elaboracao das\nespecificacoes das memórias especiais para\r\no referido sistema.',
r'Concluímos a coleta de células de todos\nos tipos para a modelagem genética.\c\nOs projetos da estrutura óssea foram\naprovados. A incubacao da estrutura biológica\r\nestá em andamento.',
r'Concluímos a simulacao de teste do programa\ndo Sistema RKS.\c\nConseguimos alterar o tipo com cada uma\ndas 18 memórias especiais.\c\nEstamos transferindo o programa do\nSistema RKS para os modelos.\c\nFoi definido o nome oficial do BK.\nSerá Type: Full.',
r'Concluímos a producao de tres modelos,\nidentificados pelos números de série 01,\r\n02 e 03.\c\nDurante os testes, os tres modelos rejeitaram\no Sistema RKS na inicializacao.\c\nLogo após essas falhas de inicializacao,\nos tres modelos de Type: Full perderam o controle.',
r'Instalamos máscaras de controle nos modelos\npara atenuar os efeitos da rejeicao ao\r\nSistema RKS.\c\nDevido ao uso dessas máscaras de controle,\nos testes de inicializacao do Sistema RKS\r\nfracassaram.\c\nOs tres modelos de Type: Full deverao ser\ncongelados por criogenia para sempre.\c\nO nome dos modelos passou de Type: Full\npara Type: Null.']):
    t[i+11]=f'Arquivo nº {ids[i]}'
    t[i+18]=f'Registro de desenvolvimento do BKP nº {ids[i]}'+r'\c\n'+v
put(755,t)
put(758,{0:r'... ... ...\c\nA cama é tao macia e aconchegante que dá\na sensacao de que voce vai afundar nela...'})
apply('story_text',759,[dict(id=r['id'],source='n/a',target='n/a',status='preserved',reason='Marcador técnico de campo nao aplicável.') for r in read(bank_path('story_text',759))['records'] if r['status']=='pending'])
