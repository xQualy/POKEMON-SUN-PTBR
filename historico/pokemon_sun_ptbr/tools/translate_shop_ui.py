"""Individual shop UI messages, preserving quantity/currency/item controls."""
from workbench import ROOT,read,write,bank_path,apply
from text_codec import parse_string,control_signature,inspect_branches
from text_policy import normalize_text

T={
0:'Dinheiro',2:'Pontos de Batalha',3:'Moedas Festival',8:r'[VAR NUM5(0000,002C)] PB',
9:r'[VAR NUM7(0000,002C)] MF',10:'Sair',13:r'Parar de escolher e voltar\npara a tela anterior.',14:'Na Bolsa:',
18:r'Aqui está.\nAgradecemos.',19:'Você nao tem dinheiro suficiente.',20:'Você nao pode levar mais deste item.',
21:'Sim',22:'Nao',23:r'Boas-vindas ao Poké Mercado!\nEm que posso ajudar?',24:'Comprar',25:'Vender',26:'Nao, valeu!',
27:'Volte sempre!',28:'Posso ajudar com mais alguma coisa?',
29:r'[VAR ITEMPLUR1][VAR ITEM2(0000)]? Claro.\nQue quantidade deseja?',
30:r'Você quer [VAR NUM2(0001)] [VAR ITEMPLUR0][VAR ITEM2(0000)].\nVai custar $[VAR NUM7(0002,002C)]. Tudo bem?',
31:r'Você quer [VAR NUM2(0001)] [VAR ITEMPLUR1][VAR ITEM2(0000)].\nVai custar $[VAR NUM7(0002,002C)]. Tudo bem?',
32:r'Você guardou sua compra\nno bolso [VAR 0112(0001)].',33:'Você também recebe uma Bola Presenteada de brinde.',
34:r'...Oh?\nVocê tem um cupom de desconto!\c\nEntao vou dar um desconto especial\nde $[VAR NUM7(0000,002C)] no total!',
35:r'Você pode usar seu cupom quantas vezes\nquiser até sair da loja.\r\nEspero que aproveite mais uma vez!',
36:r'Boas-vindas à loja de Máquinas Técnicas!\nEm que posso ajudar?',37:'Você já tem esse item!',
38:r'Nº [VAR NUM3(0000)], [VAR MOVE(0001)]?\nVai custar $[VAR NUM7(0002,002C)]. Tudo bem?',
39:r'Você guardou [VAR MOVE(0000)]\nno bolso [VAR 0112(0001)].',
40:r'Olá! Boas-vindas!\c\nDeseja trocar seus PB, Pontos de Batalha,\npor prêmios?',
41:r'Junte Pontos de Batalha e volte!\nPromete?',42:r'Sinto muito, mas você nao tem\nPontos de Batalha suficientes.',
43:r'Que quantidade de [VAR ITEMPLUR1][VAR ITEM2(0000)] deseja?',
44:r'Você quer [VAR NUM2(0001)] [VAR ITEMPLUR0][VAR ITEM2(0000)].\nVai custar [VAR NUM7(0002,002C)] PB. Tudo bem?',
45:r'Você quer [VAR NUM2(0001)] [VAR ITEMPLUR1][VAR ITEM2(0000)].\nVai custar [VAR NUM7(0002,002C)] PB. Tudo bem?',
47:r'Nao podemos fornecer mais disso hoje.\nVolte amanha, por favor.',
48:r'Nao podemos fornecer mais disso hoje.\nVolte amanha, por favor.',
49:r'[VAR iCOLOR3(0000)][VAR ITEM2(0000)]?\nVai sair por [VAR NUM7(0001,0000)] MF, tudo bem?',
50:r'[VAR iCOLOR3(0000)][VAR ITEM2(0000)]?\nVai custar [VAR NUM7(0001,0000)] MF, tudo bem?',
51:r'Entao, aqui está.\nAgradecemos a preferência!',52:r'Aqui está.\nAgradecemos a preferência!',
53:r'Você guardou [VAR MOVE(0000)]\nno bolso [VAR 0112(0001)].',54:'Entao vou pegar suas Moedas Festival.',
55:'Entao permita-me recolher suas Moedas Festival.',56:'Você nao tem Moedas Festival suficientes!',
57:'Você está sem Moedas Festival suficientes!',58:'Parece que sua Bolsa está cheia demais!',
59:'Parece que sua Bolsa está cheia demais!',60:'Em qual Pokémon deseja usar?',61:'Em qual Pokémon deseja usar?',
62:r'Mas parece que nao terá nenhum efeito\nnesse Pokémon!',63:r'Mas parece que nao terá nenhum efeito\nnesse Pokémon!',
83:'Nao gostaria de um incenso bem perfumado?',84:'Volte sempre! Vou esperar.',85:'Posso oferecer mais alguma coisa?',
86:r'Ah, [VAR ITEM2(0000)], é?\nE que quantidade gostaria?',
87:r'Bem, [VAR NUM2(0001)] conjunto de [VAR ITEM2(0000)]\nvai custar $[VAR NUM7(0002,002C)].',
88:r'Bem, [VAR NUM2(0001)] conjuntos de [VAR ITEM2(0000)]\nvao custar $[VAR NUM7(0002,002C)].',
89:r'E aqui está seu incenso!\nAgradeco, aproveite!',90:r'Desculpe, mas parece que nao há\nespaco para mais incenso.',
91:'Ah! Hum. Você nao tem esse dinheiro, meu bem!',92:r'Opa! Eu vendo ervas!\c\nAprendi por conta própria, mas minhas ervas sao boas!',
93:'Volte sempre!',94:'Mais alguma coisa hoje?',95:r'Que quantidade de [VAR ITEMPLUR1][VAR ITEM2(0000)]\nvocê quer?',
96:r'Certo, [VAR NUM2(0001)] [VAR ITEM2(0000)]!\nO total é $[VAR NUM7(0002,002C)]. Tudo bem?',
97:r'Certo, [VAR NUM2(0001)] [VAR ITEMPLUR1][VAR ITEM2(0000)]!\nO total é $[VAR NUM7(0002,002C)]. Tudo bem?',
98:r'E aqui está.\nEssas ervas sao muito eficazes, viu!',99:'Ei, você nao pode levar mais itens.',
100:r'Ah, desculpe.\nParece que você nao tem dinheiro suficiente.',101:'Boas-vindas à joalheria de Olivia!',
102:'Volte sempre!',103:'Precisa de mais alguma coisa?',
104:r'Que quantidade de [VAR ITEMPLUR1][VAR ITEM2(0000)]\ngostaria de comprar?',
105:r'Entao quer [VAR NUM2(0001)] [VAR ITEMPLUR0][VAR ITEM2(0000)].\nVai custar $[VAR NUM7(0002,002C)].',
106:r'Entao quer [VAR NUM2(0001)] [VAR ITEMPLUR1][VAR ITEM2(0000)].\nVai custar $[VAR NUM7(0002,002C)].',
107:r'Embrulhei sua compra neste lindo\npapel. Aqui está.',108:r'Você tem itens demais.\nNao pode levar mais nada.',
109:'Desculpe, mas você nao tem dinheiro suficiente.',110:r'Você se interessa por moda?\nQuer itens de moda?',
111:r'Se comecar a se interessar por moda,\nvenha falar comigo de novo.',112:'Quer comprar mais alguma coisa?',
113:r'Que quantidade de [VAR ITEMPLUR1][VAR ITEM2(0000)] você quer?',
114:r'Você quer [VAR NUM2(0001)] [VAR ITEMPLUR0][VAR ITEM2(0000)].\nVai custar $[VAR NUM7(0002,002C)].',
115:r'Você quer [VAR NUM2(0001)] [VAR ITEMPLUR1][VAR ITEM2(0000)].\nVai custar $[VAR NUM7(0002,002C)].',
116:r'Tenho certeza de que tudo o que comprou\nvai ficar perfeito em você.',
117:r'Nao está comprando demais?\nVocê nao pode levar mais nada.',118:r'Espere.\nVocê nao tem dinheiro suficiente.',
119:'Boas-vindas!',120:'Agradecemos!',121:'Oh, você tem um Cristal Z cintilante...',
122:'Você concluiu a prova de Ilima.',123:'Você concluiu a prova de Lana.',124:'Você concluiu a prova de Kiawe.',
125:'Você concluiu a prova de Mallow.',126:'Você concluiu a prova de Sophocles.',127:'Você concluiu a prova de Acerola.',
128:'Você concluiu a prova no Grande Canion de Poni.',
129:r'Parabéns!\c\nAgora você pode comprar mais itens.\nEntao...',
130:r'Você conquistou o primeiro título de Campeao de Alola.\nParabéns!\c\nAgradecemos a visita!',
131:r'Parece que seu desafio das ilhas continua,\nmesmo com o título de Campeao.',
132:r'Nós, do Poké Mercado, ficamos felizes\nem continuar apoiando sua aventura.',
133:r'Boas-vindas ao Megamercado Thrifty, onde\nas ofertas sao uma explosao! O que deseja?',
134:r'Agradecemos muito!\nVolte sempre!',135:'Posso ajudar com mais alguma coisa?',
136:r'[VAR ITEMPLUR1][VAR ITEM2(0000)], claro.\nQue quantidade gostaria de comprar?',
137:r'Você quer [VAR NUM2(0001)] [VAR ITEMPLUR0][VAR ITEM2(0000)].\nVai custar $[VAR NUM7(0002,002C)].',
138:r'Você quer [VAR NUM2(0001)] [VAR ITEMPLUR1][VAR ITEM2(0000)].\nVai custar $[VAR NUM7(0002,002C)].',
139:r'Aqui está.\nAgradecemos muito!',140:'Confira se tem dinheiro suficiente, por favor.',
141:'Sinto muito, mas você nao pode levar mais nada.',142:'Precisa de mais alguma coisa?',
143:r'Aqui está.\nAgradecemos.',
144:'Você nao pode levar mais nada!',145:r'Oi! Boas-vindas.\c\nGostaria de trocar PB, os Pontos de Batalha,\npor prêmios?',
146:'Junte Pontos de Batalha e volte!',147:r'Sinto muito, mas você nao tem\nPontos de Batalha suficientes.',
148:r'Que quantidade de [VAR ITEMPLUR1][VAR ITEM2(0000)]\ngostaria?',
149:r'Você quer [VAR NUM2(0001)] [VAR ITEMPLUR0][VAR ITEM2(0000)].\nVai custar [VAR NUM7(0002,002C)] PB. Tudo bem?',
150:r'Você quer [VAR NUM2(0001)] [VAR ITEMPLUR1][VAR ITEM2(0000)].\nVai custar [VAR NUM7(0002,002C)] PB. Tudo bem?',
151:'Mais alguma coisa?',152:r'Aqui está.\nAgradecemos.',153:'Você nao pode levar mais nada!',
}
KEEP={4,5,6,11,12,15,16,17}
if __name__=='__main__':
    b=read(bank_path('game_text',90));updates=[]
    for row in b['records']:
        if row['status']!='pending':continue
        keep=row['id'] in KEEP
        target=normalize_text(row['source'] if keep else T[row['id']])
        assert control_signature(parse_string(row['source']))==control_signature(parse_string(target)),row['id']
        inspect_branches(parse_string(target))
        updates.append({'id':row['id'],'source':row['source'],'target':target,'status':'preserved' if keep else 'translated',
            'reason':'Somente símbolos/variáveis, preservados.' if keep else 'Mensagem de loja traduzida individualmente; variáveis, moedas, quantidade e seleção de plural preservadas. Revisão independente e largura pendentes.'})
    apply('game_text',90,updates)
    write(ROOT/'reports/shop_ui_draft.json',{'processed':len(updates),'reviewed':False,
        'terms':{'BP':'PB - Pontos de Batalha','FC':'MF - Moedas Festival','Poké Mart':'Poké Mercado'}})
    print(len(updates),'shop UI records processed')
