from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
def save(n,t):
    pending=[r['id'] for r in read(bank_path('game_text',n))['records'] if r['status']=='pending']
    assert not set(pending)-set(t)
    entries(n,'\n'.join(str(i)+' '+t[i] for i in pending),'game_text')
t=dict(enumerate(['lotérica','pula-pula','casa mal-assombrada','barraca de comida','loja de variedades','tenda da sorte','tinturaria','Sair']))
stores='Loja de Bolas|Armazém|Loja de Batalha|Casa de Bebidas|Farmácia|Loja do Esforco|Cozinha Rara|Mesa de Batalha|Café da Amizade|Salao da Amizade|Equipe Vermelha|Equipe Amarela|Equipe Verde|Equipe Azul|Equipe Laranja|Equipe Azul-Marinho|Equipe Roxa|Equipe Rosa|Grandes Sonhos|Corrida do Ouro|Caca ao Tesouro|Tenda de Kanto|Tenda de Johto|Tenda de Hoenn|Tenda de Sinnoh|Tenda de Unova|Tenda de Kalos|Parque Pula-Pula|Terra do Tlim-Tlom|Casa do Tum-Tum|Ginásio Ufa-Ufa|Toca dos Fantasmas|Espaco Ardiloso|Raio Confuso|Casa Pokémon'.split('|')
labels={}
for r in read(bank_path('game_text',46))['records'][8:]:
    s=r['source']
    if ' ★' not in s:continue
    name,stars=s.split(' ',0)[0].rsplit(' ',1)
    if name not in labels:labels[name]=stores[len(labels)]
    t[r['id']]=labels[name]+' '+stars
assert len(labels)==len(stores)
save(46,t)
t={}
def seq(i,s):t.update(enumerate(s.split('|'),i))
seq(3,'Kit de Água|Kit de Leite|Kit de Sinnoh|Kit de Johto|Kit de Hoenn|Kit de Unova|Kit de Kalos|Produto Incomum|Kit de Refrigerantes|Kit de Repelentes')
seq(21,'Kit de PS|Kit de Ataque|Kit de Defesa|Kit de Velocidade|Kit de At. Esp.|Kit de Def. Esp.|Kit de Remédios|Kit de Cura Total|Kit de Reviver|Café da Manha Raro|Almoco Raro|Brunch Raro|Jantar Raro|Bufê Raro|Bebida da Amizade|Almoco da Amizade|Combo da Amizade')
seq(44,'Remédio Incomum A')
seq(95,'Oferta Especial|Kit de Limonadas|Remédio Incomum B|Kit de Mel|Kit de Brinquedos|Sobremesa Rara|Entrada Rara|Almoco de PS|Almoco de Ataque|Almoco de Defesa|Almoco de At. Esp.|Almoco de Def. Esp.|Almoco de Velocidade|Almoco de Nível 3|Almoco de Nível 5')
for start,s,cs in [(0,'Kit de Bolas','ABC'),(87,'Kit de Bolas','DEFGHIJK'),(13,'Kit de Batalha','ABCDEFGH'),(38,'Kit de Doces','ABCDEF'),(110,'Refeicao Secreta','ABCDEF')]:
    for i,c in enumerate(cs):t[start+i]=s+' '+c
for i in range(42):t[45+i]=f'Treino {chr(65+i//7)} {i%7+1} ★'
for start,qty,s in [
(200,12,'Poké Bolas|Grandes Bolas|Ultra Bolas|garrafas de Água Fresca'),(204,24,'garrafas de Leite Moomoo'),(211,12,'Refrigerantes|Repelentes Máximos'),(213,4,'Guardas Especiais|Críticos Certos|itens de Precisao X|itens de Ataque X|itens de Defesa X|itens de Atq. Esp. X|itens de Def. Esp. X|itens de Velocidade X|Aumentos de PS|Proteínas|unidades de Ferro|Carboidratos|doses de Cálcio|doses de Zinco|Hiperpocoes|Curas Totais|itens Reviver'),(287,12,'Bolas Mergulho|Bolas Ninho|Bolas Repeticao|Bolas Tempo|Bolas Crepúsculo|Bolas Cura|Bolas Rápidas|Bolas Presenteadas'),(296,12,'latas de Limonada'),(298,4,'potes de Mel|Pokébrinquedos')]:
    for i,x in enumerate(s.split('|')):t[start+i]=f'Kit economico com {qty} {x}.'
for i,x in enumerate(['Bolos Antigos','Barras de Doce da Fúria','Biscoitos de Lava','Sorvetes de Castelia','Biscoitos de Shalour']):
    t[205+i]=f'Kit com 4 {x},'+r'\nespecialidade da regiao de '+['Sinnoh','Johto','Hoenn','Unova','Kalos'][i]+'.'
t[210]='Oferta rara com um Aumento de PP.'
t[244]='Oferta especial com um Máximo Reviver.'
t[295]='Oferta especial com uma Pérola Grande.'
t[297]='Oferta especial com um Éter.'
for i,food,lim,inc in [(230,'Café da manha leve',29,1),(231,'Almoco',39,1),(232,'Brunch',49,1),(233,'Jantar requintado',79,7),(234,'Refeicao farta',89,9),(300,'Sobremesa deliciosa',59,1),(301,'Entrada deliciosa',69,1),(308,'Marmita grande',69,3),(309,'Marmita grande',79,5)]:
    t[i]=food+f' para Pokémon até o Nv. {lim}.'+r'\nFaz o Pokémon subir '+('um nível.' if inc==1 else f'{inc} níveis.')
seq(235,r'Suco refrescante.\nAumenta um pouco a amizade do Pokémon.|Almoco economico.\nAumenta a amizade do Pokémon.|Refeicao completa e farta.\nAumenta muito a amizade do Pokémon.')
for i,x in enumerate(['os PS','o Ataque','a Defesa','o At. Esp.','a Def. Esp.','a Velocidade']):
    t[238+i]=r'Aumenta muito a amizade do Pokémon,\nmas reduz bastante '+x+' base.'
    t[302+i]=r'Uma marmita grande.\nAumenta '+x+' base do Pokémon.'
    t[310+i]=r'Prato secreto. Aumenta muito a amizade do\nPokémon, mas reduz '+x+' base a zero.'
    for j,p in enumerate(['um pouco ','um pouco ','','','muito ','muitíssimo ','ao máximo ']):
        t[245+7*i+j]='Brincar aqui aumenta '+p+x+r' base\ndo Pokémon.'
save(45,t)
