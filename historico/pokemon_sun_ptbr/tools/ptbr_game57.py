from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
import textwrap,re
from ptbr_lines import entries
rs=read(bank_path('game_text',57))['records']
msgs={0:'',1:'Agradecemos por vir assistir ao filme Pokémon!',15:'Agradecemos por participar do Campeonato Mundial Pokémon!',22:'Agradecemos sua presenca no Campeonato Mundial Pokémon!',29:'Agradecemos sua visita ao evento de videogames Pokémon!',36:'Agradecemos por participar do Campeonato de Videogames Pokémon!',55:'',59:'Agradecemos sua presenca no evento Pokémon!',66:'Agradecemos sua presenca no evento Pokémon!',73:'Agradecemos sua visita ao PokéPark!',74:'Um presente do PokéPark!'}
for start,seq in [(43,'Agradecemos sua presenca no evento Pokémon!|Agradecemos por jogar Pokémon!|Agradecemos sua visita à loja!|Agradecemos por participar da Competicao de Batalha!|Agradecemos por participar do evento de videogames Pokémon!|Um presente do evento de videogames Pokémon!|Um presente do Pokémon Daisuki Club!|Agradecemos por assistir aos programas de Pokémon!|Um presente de um programa de Pokémon!|Agradecemos sua presenca no Concerto Pokémon!|Agradecemos por assistir ao desenho de Pokémon!|Agradecemos por receber esta distribuicao!'),(56,'Um presente do Pokémon Global Link!|Agradecemos sua visita ao Pokémon Global Link!|Um presente do Pokémon Global Link!'),(81,'Agradecemos sua presenca no evento!||Um presente da GAME FREAK!|Agradecemos sua presenca no estádio!||Agradecemos sua visita à Pokémon Store!|Agradecemos por jogar no Virtual Console!|Agradecemos por jogar Pokémon GO!|Agradecemos por usar o Pokémon Bank!|Agradecemos sua visita à Pokémon Shop!|Agradecemos por jogar a versao de demonstracao!'),(95,'Um presente do Clube de Treinadores Pokémon!')]:msgs.update(enumerate(seq.split('|'),start))
for i in [*range(8,15),82,85,92,93,94]:
    store=rs[i]['source'].replace(r'\n',' ').split('coming to the ')[1].split(' Please')[0].rstrip('!.')
    msgs[i]='Agradecemos sua visita ao '+store+'!'
for k,template in [(2,'Agradecemos por vir assistir ao filme Pokémon de {}!'),(16,'Agradecemos por participar do Campeonato Mundial Pokémon de {}!'),(23,'Agradecemos sua presenca no Campeonato Mundial Pokémon de {}!'),(30,'Agradecemos sua visita ao evento de videogames Pokémon de {}!'),(37,'Agradecemos por participar do evento do Campeonato de Videogames Pokémon de {}!'),(60,'Agradecemos sua presenca no evento Pokémon de {}!'),(67,'Agradecemos sua presenca no evento Pokémon de {}!'),(75,'Agradecemos sua visita ao PokéPark em {}!')]:
    for j in range(6):msgs[k+j]=template.format(2016+j)
t={}
for r in rs:
    i=r['id']
    src=r['source'].replace(r'\n',' ')
    p=msgs[i%96]
    assert re.findall(r'20\d\d',p)==re.findall(r'20\d\d',src),i
    if i>=96:
        assert 'already picked up' in src
        suffix='Você já retirou seu presente com o entregador.'
    elif 'in the game' in src:suffix='Retire seu presente com o entregador no jogo.'
    else:
        assert 'in any Pokémon Center' in src,i
        suffix='Retire seu presente com o entregador em qualquer Centro Pokémon.'
    t[i]=r'\n'.join(textwrap.wrap((p+' '+suffix).strip(),47,break_on_hyphens=False))
entries(57,'\n'.join(str(i)+' '+v for i,v in t.items()),'game_text')
