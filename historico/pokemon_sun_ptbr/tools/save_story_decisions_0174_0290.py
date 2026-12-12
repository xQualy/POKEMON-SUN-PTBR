"""Record terminology used in this story segment and final drafting refinements."""
from workbench import ROOT, read, write, bank_path, apply
from text_codec import parse_string, control_signature
from text_policy import normalize_text

terms=[
 ('Branch Manager','Gerente de Filial','title','Mesmo cargo de Faba referido como Branch Chief; manter um titulo consistente.'),
 ('Branch Chief','Gerente de Filial','title','Mesmo cargo de Faba referido como Branch Manager.'),
 ('Big Mo','Mozao','character_nickname','Apelido humano de Molayne; escolha editorial afetiva, sem inferir parentesco a partir do apelido.'),
 ('Soffy','Soffy','character_nickname','Apelido humano de Sophocles preservado enquanto a nomenclatura brasileira dos personagens aguarda confirmacao.'),
 ('Ping Totem Pokémon 2.0','Chama-Pokémon Totem 2.0','device','Nome editorial da maquina que chama o Totem por meio de sons.'),
 ('Elite Four','Elite dos Quatro','organization','Denominacao usada na apresentacao da Liga por Kukui e Hau.'),
 ('Aether House','Casa Aether','location','Denominacao editorial da casa mantida pela Fundacao Aether.'),
 ('Tapu Cocoa','Cacau Tapu','drink','Bebida e opcao de senha na base da Equipe Skull.'),
 ('Roserade Tea','Chá Roserade','drink','Bebida e opcao de senha; nome Roserade inalterado.'),
 ('Skull Tank','Regata Skull','clothing','Regata das Recrutas; manter o termo na lista de roupas.'),
 ('Grunt','Recruta','trainer_class','Classe dos integrantes da Equipe Skull; forma comum aos dois generos.'),
]
path=ROOT/'glossary.json'
data=read(path)
for en,pt,category,note in terms:
    matches=[e for e in data['entries'] if e['en']==en and e['category']==category]
    if matches:
        assert all(normalize_text(e['pt'])==normalize_text(pt) for e in matches),(en,matches)
    else:
        data['entries'].append({'en':en,'pt':pt,'category':category,'origin':'editorial',
            'note':note,'review_status':'pending_independent_review'})
write(path,data)

fixes={
 (243,1):r'Bem, tanto faz. Vou encarar você.\nFazer companhia.\c\nDiga uma coisa. O tio Grimsley vai jogar\numa moeda. Vai dar cara ou coroa?[VAR 0114(0028)]',
 (262,3):r'Eu temia que isso acontecesse.\nMas, mesmo assim...\c\nQue chato.[VAR 0114(0013)]',
 (263,12):r'De fato...\c\nO mundo nao foi mesmo gentil com você.\nVeja como isso endureceu você.\c\nSe está procurando Cosmog,\nimagino que possa estar lá embaixo.[VAR 0114(0015)]',
 (271,0):r'Ora, ora... que criancas desobedientes.\nDeviam descansar essas cabecas cansadas.[VAR 0114(0015)]',
}
for (bank,ident),target in fixes.items():
    row=read(bank_path('story_text',bank))['records'][ident]
    assert control_signature(parse_string(row['source']))==control_signature(parse_string(target))
    apply('story_text',bank,[{'id':ident,'source':row['source'],'target':target}])
print('Termos e refinamentos do trecho salvos.')
