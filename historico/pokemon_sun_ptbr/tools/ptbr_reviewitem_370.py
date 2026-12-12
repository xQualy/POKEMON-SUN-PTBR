from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
rs=read(bank_path('game_text',35))['records']
fix={int(line.split(' ',1)[0]):line.split(' ',1)[1] for line in r'''429 Bolsa resistente e espacosa para guardar\ntesouros e outros achados da mina de carvao.
437 Bloco prático para anotar seus amigos e\nos códigos de amigo deles, além de guardar\num histórico das suas partidas.
446 Vara de pesca nova e de boa qualidade.\nUse em qualquer corpo d'água para pescar\nPokémon aquáticos selvagens.
455 Flauta cujos sons ecoam como se viessem\nde outro mundo. Ninguém sabe quem a fez.
458 Pedra formada por rochas que derreteram\nem magma muito quente e voltaram a se\nsolidificar. Ainda há magma dentro dela.
471 Máquina de alta tecnologia que mostra\nonde há itens invisíveis. Para usá-la,\nprenda-a à cabeca.
485 Bolota vermelha. Seu cheiro forte\narde no nariz.
488 Bolota verde. Exala um perfume misterioso.
497 Poké Bola estranha que aumenta a amizade\ndo Pokémon selvagem com você assim que\nele é capturado.'''.splitlines()}
pairs={}
for r in rs[370:514]:
 if r['status']=='translated':pairs[(r['source'],r['target'])]=fix.get(r['id'],r['target'])
for r in rs:
 if r['status']=='translated' and (r['source'],r['target']) in pairs:fix[r['id']]=pairs[r['source'],r['target']]
approve(35,fix,'Comparacao bilíngue de descricoes de itens e duplicatas, incluindo intensidade, chance, condicoes, duracao e alcance.',ids=set(fix))
