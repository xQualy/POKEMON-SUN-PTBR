"""Per-entry start, naming, evolution and training UI translation."""
from workbench import ROOT,read,write,bank_path,apply
from text_codec import parse_string,control_signature,inspect_branches
from text_policy import normalize_text

TEXTS={89:{
0:r'O quê?\n[VAR PKNICK(0000)] está evoluindo!',
1:r'Ué?\n[VAR PKNICK(0000)] parou de evoluir!',
2:r'Parabéns! [VAR PKNICK(0000)]\nevoluiu para [VAR PKNAME(0001)]!',
3:r'[VAR PKNICK(0000)] aprendeu\n[VAR MOVE(0001)]![VAR BE05(0004)][VAR BE05(0001)]',
4:r'1, [WAIT 20]2, e[WAIT 20]... [WAIT 20]... [WAIT 20]... Pronto![VAR BE05(0003)][VAR BE05(0000)]\c\n[VAR PKNICK(0000)] esqueceu como\nusar [VAR MOVE(0001)].\c\nE...\c\n[VAR PKNICK(0000)] aprendeu\n[VAR MOVE(0002)]![VAR BE05(0004)][VAR BE05(0001)]',
5:r'[VAR PKNICK(0000)] nao aprendeu\n[VAR MOVE(0001)].',
6:r'[VAR PKNICK(0000)] quer aprender o\ngolpe [VAR MOVE(0001)].\c\nEsquecer um golpe antigo para\naprender [VAR MOVE(0001)]?',
7:'Esquecer um golpe',8:'Manter os golpes!'},
92:{0:'Seu nome?',1:r'Apelido de [VAR PKNAME(0000)]?',2:'Nome da Caixa?',3:'Sua saudacao para todos?',
4:'Seu apelido?',5:r'Que mensagem curta quer enviar\npara a outra pessoa na troca?',
6:'Qual Pokémon quer encontrar?',7:'O que diz quando fica feliz?',8:'Que tipo de Pokémon quer?',
9:'O que tem a dizer?',10:'O que vai escolher?',11:'O que diz quando fica feliz?',
12:'O que diz para incentivar os outros?',13:'Que mensagem gostaria de compartilhar?',
14:'O que vai escrever?',15:'Nome da sua Equipe de Batalha?',16:'Nome da sua Praca Festival?',
17:'Nao é possível inserir essa palavra.',18:'Você só pode inserir até cinco números.',
19:'Nao é possível inserir esse nome.',20:'Insira um apelido.',21:'Insira um nome.',
22:'Por favor, insira alguma resposta!',23:'Apagar',24:'OK',25:'Espaco',26:'Apagar',
30:r'O texto inserido aqui pode ser enviado a outras\npessoas por vários recursos de comunicacao.'},
93:{0:'Oh?',1:r'[VAR PKNAME(0000)] nasceu do Ovo!'},
94:{0:'Continuar',3:'Pokédex:',6:'Tempo de jogo:',10:'Presente Misterioso',11:'Competicao ao Vivo',
13:'Os dados salvos foram apagados!',14:'Deseja apagar todos os dados salvos?',
15:r'Depois de apagar os dados, nao será possível\nrecuperá-los.\c\nTem certeza de que deseja apagar estes dados salvos?',
16:'Sim',17:'Nao',18:r'Há um presente que você ainda nao recebeu.\n\nInicie o jogo e retire seu presente com\no entregador em qualquer Centro Pokémon.',
19:r'Preparando os dados salvos...\n\nNao desligue o console.'},
95:{3:'PS',4:'Ataque',5:'Defesa',6:'Atq. Esp.',7:'Def. Esp.',8:'Velocidade',
9:'O treino comeca agora!',10:'Este Pokémon nao pode treinar mais!',
11:r'Você nao tem [VAR iCOLOR2(0000)][VAR ITEM2(0000)].'}
}
KEEP={92:{27,28,29},94:{1,2,4,7,8,9,12},95:{0,1,2}}
if __name__=='__main__':
    counts={}
    for bank,texts in TEXTS.items():
        updates=[]
        for row in read(bank_path('game_text',bank))['records']:
            if row['status']!='pending':continue
            keep=row['id'] in KEEP.get(bank,set())
            target=normalize_text(row['source'] if keep else texts[row['id']])
            assert control_signature(parse_string(row['source']))==control_signature(parse_string(target)),(bank,row['id'])
            inspect_branches(parse_string(target))
            reason=('Somente variável, símbolo ou marcador japonês de desenvolvimento (dummy); preservar identidade técnica.' if keep else
                    'Texto interpretado individualmente no contexto de menu, evolução, nomeação ou treino. Revisão posterior e largura pendentes.')
            updates.append({'id':row['id'],'source':row['source'],'target':target,
                'status':'preserved' if keep else 'translated','reason':reason})
        apply('game_text',bank,updates)
        counts[bank]=len(updates)
    write(ROOT/'reports/start_evolution_ui_draft.json',{'processed':counts,'reviewed':False,'runtime_tested':False})
    print(counts)
