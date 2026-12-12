"""Record bounded, individual source/target reviews; no visual-fit claim."""
import sys
from workbench import ROOT, read, write, bank_path, apply

FIXES = {
    (18,20): r'E quanto à cor?\nTem alguma que você quer muito experimentar?',
    (20,6): r'Nossa, cinco dígitos coincidiram!\c\nVocê tem uma sorte incrível!\nGanhou o prêmio máximo: uma Bola Mestra!',
    (21,52): r'Dicas de Treinador\c\nVocê pode usar uma MT quantas vezes quiser.\c\nEnsine golpes de tipos diferentes aos seus\nPokémon para que sua equipe sempre\r\nconsiga batalhar com vantagem!',
    (21,55): r'Agência de Turismo de Alola\n“O lugar para descobrir os tesouros secretos de Alola!”',
    (21,102): r'Rota 17\n“A baixada que leva à Cidade de Po.”',
    (21,104): r'Biblioteca de Malie\n“Feita para facilitar a leitura.”',
    (21,106): r'Corpo de Bombeiros de Malie\n“Bombeiros com garra e fogo sob controle!”',
    (21,113): r'Grande Canion de Poni\n“O caminho para prestar homenagem no santuário.”',
    (24,2): r'Mas chega de descanso!\nHora de tirar tudo dessas caixas![VAR 0114(0004)]',
    (28,3): r'Talvez estejam todos lá atrás,\nna Trilha Mahalo.\c\nÉ lá que ficam as ruínas da nossa\ndivindade guardia, Tapu Koko...[VAR 0114(0005)]',
    (32,0): r'Está pensando em visitar as ruínas antigas?\nSe for, tome cuidado no caminho.\c\nA ponte que leva até lá\njá esteve em melhores condicoes.',
    (40,8): r'Mas a ponte caiu, e achei que os dois\nfossem cair no fundo da ravina...\c\nFoi quando a divindade guardia da ilha\nveio voando salvá-los![VAR 0114(0006)]',
    (40,14): r'Venham, meus Pokémon!\nVamos dar uma olhada em vocês![VAR 0114(0008)]',
    (43,17): r'Hum...\c\nNao gosto muito de ver os Pokémon se machucarem\nem batalhas... mas vou assistir por você.[VAR 0114(0006)]',
    (43,24): r'Se maltratar seus Pokémon, a divindade guardia\nvai castigar você com um raio!\r\nMas as criancas riem quando eu digo isso.',
    (45,0): r'Que por do sol deslumbrante!\nCerto, hoje eu finalmente desfaco a mudanca—[VAR 0114(0004)]',
    (45,6): r'Eu e Meowth vamos tirar tudo\ndestas caixas. Você vai ver![VAR 0114(0004)]',
    (51,1): r'No festival de hoje, agradecemos às grandes\ndivindades Pokémon guardias por\r\nsempre permanecerem ao nosso lado.[VAR 0114(0008)]',
    (52,10): r'Entao vocês dois vao participar da batalha?\c\nNao gosto de ver Pokémon se enfrentando,\nporque muitas vezes acabam se machucando...\c\nMas parece ser um evento importante, entao\nvou fazer questao de assistir aos dois.[VAR 0114(0006)]',
    (53,3): r'Que esta batalha Pokémon seja uma oferenda\nà divindade guardia da ilha, Tapu Koko![VAR 0114(0008)]',
}

if __name__ == '__main__':
    first,last=map(int,sys.argv[1:3])
    assert 18 <= first <= last <= 60
    reviewed=[]
    corrected=[]
    for bank in range(first,last+1):
        updates=[]
        for row in read(bank_path('story_text',bank))['records']:
            key=(bank,row['id'])
            fix_reviewed=row['status']=='reviewed' and key in FIXES and row['target']!=FIXES[key]
            if row['status']!='translated' and not fix_reviewed:
                continue
            updates.append({'id':row['id'],'source':row['source'],
                'target':FIXES.get(key,row['target']), 'status':'reviewed',
                'reviewed_by':'root',
                'override_review':fix_reviewed,
                'reason':'Leitura individual do original e do alvo: sentido, voz, condições, números, termos e controles. Adequação visual e execução ainda não verificadas.'})
            reviewed.append(f'{bank}/{row["id"]}')
            if key in FIXES:
                corrected.append(f'{bank}/{row["id"]}')
        if updates:
            apply('story_text',bank,updates)
    write(ROOT/f'reports/story_{first:04d}_{last:04d}_review.json',{
        'reviewed_entries':len(reviewed),'ids':reviewed,'corrected_ids':corrected,
        'runtime_tested':False,'visual_fit_approved':False,
        'item_reference':'https://pokemongo.com/pt-BR/news/masterball',
    })
    print(len(reviewed),'story entries reviewed')
