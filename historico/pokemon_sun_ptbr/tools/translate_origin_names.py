"""Locations and gift origins (68--70), with IDs and original names retained."""
from workbench import ROOT,read,write,bank_path,apply
from text_policy import normalize_text
from text_codec import parse_string,control_signature

texts={68:{
0:'um lugar encantador',1:'um lugar distante',2:'um filme de Pokémon',9:'um Centro Pokémon',
10:'a série animada de Pokémon',22:'uma Pokémon Store',23:'um WCS',30:'o Mundial',37:'um VGE',
44:'um evento de Pokémon',45:'uma Competicao de Batalha',46:'um evento de jogos',
47:'o Clube Pokémon Daisuki',48:'um programa de TV de Pokémon',49:'um concerto',
50:'um presente online',51:'o PGL',58:'um evento de Pokémon',72:'um local de eventos',
74:'um estádio',82:'um jogo do Virtual Console',85:'uma loja de Pokémon',
86:'uma versao de demonstracao',87:'o Clube de Treinadores Pokémon'},
69:{0:'uma pessoa desconhecida',1:'ajudantes do Bercário',2:'um cacador de tesouros',3:'uma pessoa idosa nas fontes termais'},
70:{0:'uma Troca por Conexao',1:'uma Troca por Conexao',2:'a regiao de Kanto',3:'a regiao de Johto',
4:'a regiao de Hoenn',5:'a regiao de Sinnoh',6:'uma terra distante',8:'a regiao de Unova',
9:'a regiao de Kalos',12:'a regiao de Kanto',13:'a regiao de Hoenn',14:'a regiao de Alola'}}

for offset,year in enumerate(range(2016,2022)):
    texts[68][3+offset]=f'Filme Pokémon de {year}'
    texts[68][31+offset]=f'Mundial de {year}'
    texts[68][52+offset]=f'um evento de Pokémon de {year}'
    texts[68][59+offset]=f'um evento de Pokémon de {year}'
    texts[68][76+offset]=f'o VGC {year}'

preserved68=set(range(11,22))|set(range(24,30))|set(range(38,44))|set(range(65,72))|{73,75,83,84}
preserved70={7,10,11,15}
if __name__=='__main__':
    totals={}
    for bank in (68,69,70):
        updates=[]
        for row in read(bank_path('game_text',bank))['records']:
            if row['status']!='pending':continue
            i=row['id']
            keep=(bank==68 and i in preserved68) or (bank==70 and i in preserved70)
            target=row['source'] if keep else texts[bank][i]
            assert control_signature(parse_string(row['source']))==control_signature(parse_string(normalize_text(target)))
            updates.append({'id':i,'source':row['source'],'target':target,
                'status':'preserved' if keep else 'translated',
                'reason':('Nome de serviço, estabelecimento ou evento com sigla/ano preservado como identidade; marcador de ausência quando composto por travessões.' if keep else
                          'Origem localizada por entrada, preservando anos e nomes próprios; revisão dos encaixes gramaticais nas telas de resumo ainda pendente.')})
        apply('game_text',bank,updates)
        totals[bank]=len(updates)
    write(ROOT/'reports/origin_names_draft.json',{'processed':totals,'reviewed':False,'consumer_grammar_pending':True})
    print(totals)
