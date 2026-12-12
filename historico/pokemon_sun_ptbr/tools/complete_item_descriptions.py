"""Complete individually inspected item families and Alola-specific descriptions."""
import re
from workbench import ROOT,read,write,bank_path,apply
from text_codec import parse_string,control_signature
from text_policy import normalize_text

def canonical(text):return re.sub(r' +',' ',text.replace(r'\n',' ')).strip()

EXPLICIT={
795:r'Uma linda tampinha que emite um brilho prateado.\nAlgumas pessoas ficam felizes em receber uma.',
796:r'Uma linda tampinha que emite um brilho dourado.\nAlgumas pessoas ficam felizes em receber uma.',
797:r'Uma pulseira misteriosa que permite usar o Poder Z.\nExige tanto a forca de vontade quanto\na forca física do Treinador que a usa.',
835:r'Converte o Poder Z em cristais que transformam\nRelampago de Pikachu de boné em\num Movimento Z exclusivo.',
836:r'Uma forma cristalizada do Poder Z.\nTransforma Relampago de Pikachu de boné\nem um Movimento Z.',
841:r'Uma bolsa para levar ingredientes\ncoletados na prova de Mallow na selva.',
842:r'Uma Vara de Pesca feita pela capita Lana.\nLance a linha sobre pedras submersas para\npescar Pokémon aquáticos selvagens.',
843:r'A máscara que pertence ao Royal Mascarado.\nParece que o próprio lutador profissional\na costura em uma máquina.',
844:r'Um bilhete que permite organizar\numa missao na Praca Festival.',
845:r'Pedra confiada a você por um Pokémon venerado\ncomo divindade guardia em Alola. Dizem\nque seu modo de cintilar esconde um segredo.',
846:r'Ao usar, Pokémon selvagens pedem ajuda mais\nfacilmente. Se um Pokémon a segurar, sua Velocidade\naumenta ao ser intimidado. Só pode ser usada uma vez.',
847:r'Um item para guardar Núcleos e Células de Zygarde.\nTambém serve para ensinar golpes a Zygarde.',
849:r'Uma pedra peculiar que pode fazer certas\nespécies de Pokémon evoluírem. Tem um\npadrao inconfundível de floco de neve.',
850:r'Ao digitar certos números neste pager, você\npode chamar Pokémon de montaria num instante.',
851:r'Poké Bola especial feita para capturar Ultracriaturas.\nTem pouca chance de sucesso com outros Pokémon.',
852:r'Uma especialidade local de Alola: pao frito.\nPode ser usado uma vez para curar todas\nas condicoes de estado de um Pokémon.',
853:r'Néctar de flores obtido no Prado de Ula’ula.\nMuda a forma de certas espécies de Pokémon.',
854:r'Néctar de flores obtido no Prado de Melemele.\nMuda a forma de certas espécies de Pokémon.',
855:r'Néctar das flores dos arbustos\nna Avenida Royal.\nMuda a forma de certas espécies de Pokémon.',
856:r'Néctar de flores obtido no Prado de Poni.\nMuda a forma de certas espécies de Pokémon.',
857:r'Dizem que seus sons eram oferecidos\ncomo forma de gratidao ao\nPokémon Lendário do sol.',
858:r'Dizem que seus sons eram oferecidos\ncomo forma de gratidao ao\nPokémon Lendário da lua.',
860:r'Um cartao misterioso. Nele está escrito\num pedido para você ir a um quarto de hóspedes\nem um motel de Akala, na Rota 8.',
879:r'Item para um Pokémon segurar. Prolonga\na duracao do campo criado pelo golpe\nou pela habilidade de quem o segura.',
880:r'Item para um Pokémon segurar. Estes protetores\no protegem dos efeitos causados\npelo contato direto com o alvo.',
881:r'Item para um Pokémon segurar. Aumenta a Defesa\nno Campo Elétrico. Só pode ser usado uma vez.',
882:r'Item para um Pokémon segurar. Aumenta a Def. Esp.\nno Campo Psíquico. Só pode ser usado uma vez.',
883:r'Item para um Pokémon segurar. Aumenta a Def. Esp.\nno Campo de Névoa. Só pode ser usado uma vez.',
884:r'Item para um Pokémon segurar. Aumenta a Defesa\nno Campo de Grama. Só pode ser usado uma vez.',
}

if __name__=='__main__':
    bank=read(bank_path('game_text',35))
    types={r['source']:r['target'] for r in read(bank_path('game_text',107))['records']}
    moves={r['source']:r['target'] for r in read(bank_path('game_text',113))['records']}
    updates=[]
    families={}
    for row in bank['records']:
        if row['status']!='pending':continue
        i=row['id'];source=canonical(row['source'])
        if i in EXPLICIT:
            target=EXPLICIT[i];family='individually_authored'
        elif 656<=i<=685 or 752<=i<=764 or 767<=i<=770:
            m=re.fullmatch(r'One of a variety of mysterious Mega Stones\. Have ([A-Za-z]+) hold it, and this stone will enable it to Mega Evolve during battle\.',source)
            assert m,(i,source)
            species=m[1]
            target=rf'Uma das misteriosas Megapedras.\nSe {species} a segurar, poderá\nmegaevoluir durante a batalha.'
            family='mega_stones_exact_source_template'
        elif 776<=i<=793:
            m=re.fullmatch(r'This is a crystallized form of Z-Power\. It upgrades ([A-Za-z]+)-type moves to Z-Moves\.',source)
            assert m,(i,source)
            target=rf'Forma cristalizada do Poder Z. Transforma golpes\ndo tipo {types[m[1]]} em Movimentos Z.'
            family='held_type_z_crystals_exact_source_template'
        elif 807<=i<=824:
            m=re.fullmatch(r'It converts Z-Power into crystals that upgrade ([A-Za-z]+)-type moves to \1-type Z-Moves\.',source)
            assert m,(i,source)
            target=rf'Converte Poder Z em cristais que transformam golpes\ndo tipo {types[m[1]]} em Movimentos Z desse tipo.'
            family='bag_type_z_crystals_exact_source_template'
        elif i in (794,798,799,800,801,802,803,804,805,806,825,826,827,828,829,830,831,832,833,834):
            held=i<807
            prefix='This is a crystallized form of Z-Power. It upgrades ' if held else 'It converts Z-Power into crystals that upgrade '
            suffix=' to a Z-Move.' if held else ' to an exclusive Z-Move.'
            assert source.startswith(prefix) and source.endswith(suffix),(i,source)
            expression=source[len(prefix):-len(suffix)]
            who,move=expression.split('’s ',1)
            assert who in ('Pikachu','Decidueye','Incineroar','Primarina','the tapu','Marshadow','Alolan Raichu','Snorlax','Eevee','Mew'),(i,who)
            owned=('dos tapu' if who=='the tapu' else 'de '+who)
            title=moves[move]
            if held:
                first=r'Forma cristalizada do Poder Z. Transforma'
                second=f'{title} {owned}'
                last='em um Movimento Z.'
            else:
                first='Converte Poder Z em cristais que transformam'
                second=f'{title} {owned}'
                last='em um Movimento Z exclusivo.'
            if row['source'].count(r'\n')==2:
                target=first+r'\n'+second+r'\n'+last
            else:target=first+r'\n'+second+' '+last
            family='exclusive_z_crystals_exact_source_template'
        elif 904<=i<=920:
            m=re.fullmatch(r'A memory disc that contains ([A-Za-z]+)-type data\. It changes the type of the holder if held by a certain species of Pokémon\.',source)
            assert m,(i,source)
            target=rf'Disco de memória com dados do tipo {types[m[1]]}.\nMuda o tipo de quem o segura, se for\num Pokémon de uma certa espécie.'
            family='memory_discs_exact_source_template'
        else:raise AssertionError((i,source))
        target=normalize_text(target)
        assert control_signature(parse_string(row['source']))==control_signature(parse_string(target)),(i,'controls')
        assert row['source'].count(r'\n')==target.count(r'\n'),(i,'line count')
        updates.append({'id':i,'source':row['source'],'target':target,'status':'translated',
            'reason':'Descrição interpretada no contexto do item; texto inteiro da família conferido antes de composição por espécie/tipo/golpe. Nomes originais dos Pokémon preservados. Revisão independente e largura pendentes.'})
        families.setdefault(family,[]).append(i)
    apply('game_text',35,updates)
    write(ROOT/'reports/item_descriptions_completion.json',{'processed':len(updates),'families':families,
        'remaining_ids':[r['id'] for r in read(bank_path('game_text',35))['records'] if r['status']=='pending'],
        'independently_reviewed':False})
    print(len(updates),'remaining item descriptions translated')
