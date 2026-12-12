"""Specific corrections from a second reading; drafts remain unapproved."""
from workbench import ROOT,read,write,bank_path,apply
from text_codec import parse_string,control_signature
changes={
 (97,193):r'O Pokémon sai da batalha por medo quando seus PS\ncaem à metade ou abaixo disso.',
 (97,210):r'Derrotar um adversário fortalece o laco do Pokémon\ncom seu Treinador, transformando-o em Ash-Greninja.\nO golpe Estrela Ninja de Água fica mais poderoso.',
 (35,797):r'Pulseira misteriosa que permite aos Pokémon\nusar Poder Z, exigindo forca física e\nforca de vontade do Treinador que a usa.',
}
for (bank,i),target in changes.items():
    row=read(bank_path('game_text',bank))['records'][i]
    assert control_signature(parse_string(row['source']))==control_signature(parse_string(target)),(bank,i)
    apply('game_text',bank,[{'id':i,'source':row['source'],'target':target,'status':'translated',
        'reason':'Refinamento por segunda leitura: saída da batalha, concordância do golpe ou agente que usa Poder Z. Revisão independente ainda pendente.'}])
g=read(ROOT/'glossary.json')
terms=[('Battle Points','Pontos de Batalha','PB'),('Festival Coins','Moedas Festival','MF'),('Poké Mart','Poké Mercado',None)]
for en,pt,short in terms:
    existing=next((e for e in g['entries'] if e['en']==en),None)
    entry={'en':en,'pt':pt,'category':'currency' if short else 'facility','origin':'editorial',
        'note':'Decisão editorial para os menus de loja; valores e unidades de jogo preservados.'}
    if short:entry['abbreviation']=short
    if existing:existing.update(entry)
    else:g['entries'].append(entry)
write(ROOT/'glossary.json',g)
print('3 draft corrections and shop terms saved')
