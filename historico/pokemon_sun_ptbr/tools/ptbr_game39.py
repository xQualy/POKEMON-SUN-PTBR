from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
from ptbr_series import series
rs=read(bank_path('game_text',42))['records']
apply('game_text',42,[dict(id=r['id'],source=r['source'],target=r['source'],status='preserved',reason='Expressao de aula de idioma usada nas missoes de Game 39, registros 162 a 169.') for r in rs if r['source'] in {v['source'] for v in rs[323:347]} and r['status']=='translated'])
series(39,r'''2 Período (UTC)|Em andamento!|Encerrada.|@/@/20@ @:@ a @/@/20@ @:@|Meta
8 Até @/@/20@ às @:@|Recordes atuais de @|Recordes de @
12 Recompensa|@ a @ MF|@ MF|@Sem participar@|NOVO RECORDE!|@Recebida em @/@/20@ às @:@.@|Resultado final|@Retire a recompensa na recepcao.@|Participar|Consultando dados...\nAguarde.|Atualizando dados...\nAguarde.|Quer participar desta missao global?|Dados da missao global atualizados.\c|Você se inscreveu na missao global.\c\nSe bater um recorde na missao, atualize a\nmarca falando com a recepcionista na Praca\r\nFestival e escolhendo “Conferir” ou usando\r\no Game Sync.\c|Nao há missoes globais em andamento.\c|Chegou uma recompensa da missao global.\c\nRetire-a na recepcao.\c|O servidor está ocupado. Nao foi possível\natualizar as missoes globais.\c\nAguarde e volte mais tarde.\c|O servidor está ocupado. Nao foi possível\nfazer a inscricao na missao global.\c\nAguarde e tente de novo mais tarde.\c
31 Tempo restante:|Pontos totais:|Pontos individuais:|Participantes:
39 Sair|Cumprimente Treinadores experientes!|Mande um recado aos iniciantes!|Ache quem está amando!|Ache quem está só!|Pesquisa sobre amigos!|Pesquisa sobre amigas!|Ache os primogênitos!|Ache os filhos do meio!|Ache os caculas!|Ache os filhos únicos!|O que vale é a personalidade!|O que vale é a aparência!|Segredo é pra guardar!|Segredo é pra contar!|Sossego nas horas vagas?|Diversao fora de casa!|Encontre seus fas!|Grande concurso de fantasias!
75 Intercambio cultural!|Desvende os disfarces!|Nada melhor que ser você mesmo!
83 Mostre seus músculos!
85 Quebre rochas depressa!
95 Teste de vantagens de tipos!
97 Teste de vantagens de tipos inversas!
151 Em meio à multidao da Praca Festival, seus fas\nse vestiram como você. Encontre-os!|Seus fas vao fazer um concurso de fantasias!\nEncontre quem nao acertou bem no figurino\ne dê algumas dicas!
170 Encontre quem usa um idioma diferente do seu!\n\nDicas:\n･ Saudacoes em outros idiomas\n･ Agradecimentos em outros idiomas|Ache quem se disfarcou com chapéu e óculos.|Ache quem nao usou chapéu e óculos\npara se disfarcar.
178 Mostre que você e Machamp sao incríveis!\n\nConverse com as pessoas. Se um número suficiente\ndelas disser que vocês sao a dupla perfeita,\nvocê vence a missao!\n\nDicas:\n･ Procure quem parece feliz.\n
180 Monte em Tauros e quebre as rochas que\naparecem na Praca Festival!
190 Teste as vantagens entre tipos! Escolha um tipo\nsupereficaz contra o Pokémon que a pessoa\nmencionar!
192 Teste as vantagens entre tipos! Escolha um tipo\nsupereficaz contra o Pokémon que a pessoa\nmencionar!\nCuidado! As vantagens estao invertidas.
230 Pegue muitos Pokémon!|Troque Pokémon pelo GTS!|Choque muitos Ovos!|Colha Pokéfeijoes!|Faca muitos pontos com o Pokévisor!|Ache Pokémon com a Busca Insular!|Pegue Crabrawler!|Defenda seu título da Liga!|Pesque Pokémon em pontos raros!|Venca Batalhas Reais!|Tente a sorte!|Ganhe PB na Árvore de Batalha!
242 Pegue o máximo de Pokémon selvagens que puder\ndurante a missao!|Troque o máximo de Pokémon que puder pelo GTS\ndurante a missao!|Choque o máximo de Ovos de Pokémon que puder\ndurante a missao!|Colha o máximo de Pokéfeijoes que puder no\nPoké Pelago durante a missao!|Use o Pokévisor para tirar o máximo de fotos\nque puder com mais de 10.000 pontos!|Encontre o máximo de Pokémon que puder\ncom a Busca Insular!|Pegue o máximo de Crabrawler que puder!\nEles se escondem atrás das Frutas!|Defenda seu título da Liga Pokémon o máximo\nde vezes que puder durante a missao!|Ache pontos de pesca com bolhas e pesque o\nmáximo de Pokémon ou itens que puder durante\na missao!|Venca o máximo de Batalhas Reais na categoria\nMestre que puder durante a missao!|Ganhe na loteria da Praca Festival e dos postos\nde turismo o máximo de vezes que puder durante\na missao!|Ganhe o máximo de Pontos de Batalha que puder\nna Árvore de Batalha durante a missao!|Sim|Nao
257 Calculando os pontos!|Esta missao global já terminou.\nNao é possível participar.\c''')
t={}
for i,x in enumerate('lotéricas|pula-pulas|casas mal-assombradas|barracas de comida|lojas de variedades|tendas da sorte|tinturarias'.split('|')):
    t[58+i]='Leve gente para '+x+'!'
    t[153+i]='Atraia clientes para '+x+r'!\n\nPara vencer, deixe os clientes satisfeitos!'
for i,x in enumerate(['japonês','inglês','francês','italiano','alemao','espanhol','coreano','chinês tradicional e simplificado']):
    t[67+i]='Aula de '+x+'!'
    t[162+i]=r'Cumprimente quem está jogando em\n'+x.replace(' e ',' ou ')+r'!\n\nDicas:'+''.join(r'\n･ '+rs[j+i]['source'] for j in (323,331,339))
for i,x in enumerate(['vermelho','verde','laranja','roxo','amarelo','azul','azul-marinho','rosa']):
    t[87+i]='Pesquise a cor '+x+'!'
    t[182+i]=r'Ache quem tingiu todas as pecas de roupa\nem tons de '+x+r'.\n\nDicas:'+''.join(r'\n･ '+x.capitalize()+' '+a for a in ['pastel','escuro','vivo'])
for j in range(2):
    for i,x in enumerate('Normal Fogo Água Elétrico Planta Gelo Lutador Venenoso Terrestre Voador Psíquico Inseto Pedra Fantasma Dragao Sombrio Aco Fada'.split()):
        t[99+18*j+i]=f'Ache fas do tipo {x}! Parte {j+1}'
        t[194+18*j+i]=r'Fale com quem gosta de Pokémon do tipo '+x+r'!\n\nDicas:\nEssas pessoas falam de Pokémon que '+(r'nao\naparecem em Alola.' if j else r'sao\ncomuns em Alola.')
phrases=r'''Cumprimente com muita educacao quem joga\nPokémon há 5 anos ou mais!
Mande uma mensagem a quem joga Pokémon\nhá 5 anos ou menos!
Fale com quem ama alguém!
Ache quem nao ama ninguém e converse\ncom essas pessoas!
Bata um papo animado com quem tem\nmuitos amigos!
Bata um papo animado com quem tem\nmuitas amigas!
Converse com quem nasceu antes de todos\nos irmaos!
Converse com quem é do meio entre os irmaos!
Converse com quem nasceu depois de todos\nos irmaos!
Converse com quem nao tem irmaos!
Ache quem valoriza mais a personalidade\ndo que a aparência!
Ache quem valoriza mais a aparência do que\na personalidade!
Encontre pessoas discretas que sabem guardar\num segredo!
Encontre quem tem a língua solta e nao sabe\nguardar segredo!
Descubra quantas pessoas gostam de passar\no tempo livre em casa.
Descubra quantas pessoas gostam de sair\nde casa nas horas vagas.'''.splitlines()
for i,x in enumerate(phrases):
    hint=rs[[*range(366,376),377,376,378,379,380,381][i]]['target']
    t[135+i]=x+r'\n\nDicas:\n･ '+hint+r'\n･ Conheca bem as pessoas da sua lista VIP.'
entries(39,'\n'.join(str(i)+' '+v for i,v in t.items()),'game_text')
