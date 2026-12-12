"""Focused fixes for inspected lines, kept separate from pending-only drafts."""
from story_batch import make_branch
from workbench import apply,read,bank_path

fixes={
(61,18):r'Rotom!\c\nVem cá! Melhorei sua Pokédex favorita!\c\nDá uma Mao Amiga pra\n[VAR TRNAME(0000)], tá?[VAR 0114(0005)]',
(69,5):r'Minha prova acontece na Caverna Verdant.\nA prova do capitao Ilima.[VAR 0114(000C)]',
(80,1):r'É nisso que dá essa juventude ter\ntanto tempo livre e nada para fazer!',
(81,0):r'Ei, ei, ei, presta atencao!\c\nSeja a hora, seja o lugar,\na Equipe Skull nao vai te cumprimentar![VAR 0114(0030)]',
(82,5):r'Espero que vá à Caverna Verdant\ne tente a prova... a [VAR COLOR(0001)]prova de Ilima[VAR COLOR(0000)]!\c\nVocê chega lá pela Rota 2...\nSua Rotom Dex vai mostrar o caminho.[VAR 0114(000C)]',
(83,2):r'Mas você...\c\nVai enfrentar sua primeira prova?\nVai à Caverna Verdant?[VAR 0114(0006)]',
(87,1):r'Vou Anabocanhar essas Frutas!\nE ninguém vai Figycar no meu caminho![VAR 0114(0032)]',
(90,5):r'Humm, Suco de Caxi! Eu adoro![VAR 0114(0007)]',
(121,23):r'Ah, olha só o Gladiozinho!\nQue cara descolado, hein? He, he, he...[VAR 0114(0031)]',
}
for bank,ids,old,new in [
    (108,[6,7],'Pedra Brilhante','Pedra Cintilante'),
    (109,[5,9,12],'Chamador de Montaria','Pager de Montaria'),
    (110,[0],'Chamador de Montaria','Pager de Montaria'),
]:
    for i in ids:
        r=read(bank_path('story_text',bank))['records'][i]
        if r['target'] and old in r['target']:
            fixes[bank,i]=r['target'].replace(old,new)
for (b,i),text in fixes.items():
    row=read(bank_path('story_text',b))['records'][i]
    apply('story_text',b,[{'id':i,'source':row['source'],'target':text,'status':'translated'}])
