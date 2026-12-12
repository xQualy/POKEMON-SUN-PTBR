"""Manual battle-condition descriptions and battle UI; faithful Gen VII effects."""
import re
from workbench import read,write,apply,bank_path,ROOT
from text_codec import parse_string,control_signature,inspect_branches
from text_policy import normalize_text
moves=read(bank_path('game_text',113))['records']
by_en={r['source']:r for r in moves}
def move(en):
    r=by_en[en];assert r['status']=='reviewed';return r['target']
ability={r['source']:r['target'] for r in read(bank_path('game_text',96))['records']}
T={
2:'Ensolarado',3:r'Tempo ensolarado.\nAumenta o poder dos golpes de Fogo e\nreduz o poder dos golpes de Água.',
4:'Chuva',5:r'Tempo chuvoso.\nAumenta o poder dos golpes de Água e\nreduz o poder dos golpes de Fogo.',
6:'Tempestade de areia',7:r'Tempestade de areia.\nCausa dano a cada turno a Pokémon que\nnao sejam de Pedra, Terrestre ou Aco.\nAumenta a Def. Esp. dos Pokémon\ndo tipo Pedra.',
8:'Granizo',9:r'Chuva de granizo.\nCausa dano a cada turno a Pokémon\nque nao sejam do tipo Gelo.',
11:r'Pokémon no chao nao adormecem\npor cinco turnos.\nAumenta o poder dos golpes Elétricos.',
13:r'Pokémon no chao recuperam um pouco de PS\npor cinco turnos.\nAumenta o poder dos golpes de Planta.',
15:r'Pokémon no chao nao sofrem condicoes\nde estado por cinco turnos. Também reduz\npela metade o dano de golpes de Dragao.',
17:r'Pokémon mais lentos agem primeiro\npor cinco turnos.',
19:r'Pokémon nao podem usar os itens que\nseguram por cinco turnos.',
21:r'A Defesa e a Def. Esp. dos Pokémon\nsao trocadas por cinco turnos.',
22:'Acertos críticos ↑',23:'Aumenta a chance de acerto crítico.',24:'Confusao',
25:r'O Pokémon pode ferir a si mesmo\npor um a quatro turnos.',26:'Paixao',
27:r'O Pokémon tem menos chance de atacar\nPokémon do sexo oposto.',
29:r'Reduz os PS do Pokémon a cada turno\nenquanto ele dorme.',30:'Sonolência',
31:r'O Pokémon adormece ao fim do turno\nse permanecer no campo de batalha.',
33:r'Por causa de {Encore}, o Pokémon só pode\nusar [VAR MOVE(0000)] por três turnos.',
34:'Sem Habilidade',35:'A Habilidade do Pokémon perde o efeito.',
37:r'O Pokémon nao pode usar o mesmo golpe\nduas vezes seguidas.',
39:r'Dobra a Velocidade dos Pokémon\nem batalha por quatro turnos.',
41:r'Os golpes do adversário nao causam\nacertos críticos.',
43:r'Se o Pokémon desmaiar por um golpe\nadversário, os PP desse golpe ficam em 0.',
45:r'O Pokémon nao recupera PS por golpes,\nHabilidade ou itens segurados por cinco turnos.',
46:'Identificado',
47:r'O Pokémon pode ser atingido por certos\ngolpes que normalmente nao o afetam.\nAo ser atacado, seus aumentos de evasao\nsao ignorados.',
49:r'O Pokémon nao pode usar [VAR MOVE(0000)]\npor quatro turnos.',50:'Sem fuga',
51:'O Pokémon nao pode fugir nem ser trocado.',
53:r'Depois de travar a mira no alvo, o próximo\ngolpe do Pokémon sempre o acerta.',
55:r'Por cinco turnos, o Pokémon nao pode usar\nseu item segurado nem receber outros itens.',
57:r'O poder do golpe Elétrico do Pokémon dobra\nno turno seguinte ao carregamento.',
59:r'Golpes acertam mais facilmente por cinco turnos.\nGolpes Terrestres acertam Pokémon Voadores\ne Pokémon com a Habilidade {Levitate}.\nGolpes que fazem voar nao podem ser usados.',
61:r'Os atributos do Pokémon nao podem ser\nreduzidos por cinco turnos.',
63:r'Protege o Pokémon de condicoes de estado\npor cinco turnos.',
65:'Causa dano a Pokémon que entram na batalha.',
67:r'A Defesa e a Def. Esp. do Pokémon\naumentam enquanto ele acumula energia.',
69:r'O Pokémon só pode usar golpes\nque causam dano.',
71:r'Golpes que nao causam desmaio em um só\nacerto sempre atingem o Pokémon por três turnos.\nGolpes Terrestres nao acertam o Pokémon.',
73:r'Golpes Terrestres nao acertam o Pokémon\npor cinco turnos.',
75:r'A armadilha envenena os Pokémon\nque entram na batalha.\nNao afeta Pokémon Voadores nem\nPokémon com a Habilidade {Levitate}.',
77:r'O poder dos golpes Elétricos cai\npela metade por cinco turnos.',
79:r'Os PS do Pokémon sao restaurados no turno\nseguinte ao uso de {Wish}.',
81:r'Reduz a Velocidade dos Pokémon\nque entram na batalha.',
83:r'O Pokémon restaura PS ao fim\nde cada turno.\nPokémon enraizados nao podem ser trocados.',
85:r'O Pokémon sofre dano ao fim\nde cada turno.',
87:'O tipo Fantasma é adicionado ao Pokémon.',
89:r'O dano de ataques especiais é reduzido\npela metade por cinco turnos.',
91:r'O dano de ataques físicos é reduzido\npela metade por cinco turnos.',
93:r'Pokémon afetados por {Imprison} nao podem\nusar golpes que também sejam conhecidos\npelo usuário de {Imprison}.',
95:r'Todos os Pokémon que ouviram {Perish Song}\ndesmaiam após três turnos.',
97:r'A armadilha fere Pokémon que entram na batalha.\nNao afeta Pokémon Voadores nem\nPokémon com a Habilidade {Levitate}.',
99:r'Reduz o poder dos golpes de Fogo pela metade\npor cinco turnos.',
101:r'O Pokémon faz seu adversário desmaiar\nse o adversário o fizer desmaiar.',
103:r'O tipo Planta é adicionado\nao Pokémon.',
105:r'{Leech Seed} rouba os PS do Pokémon\ne restaura os PS do adversário ao fim\nde cada turno.',
107:'O golpe nao erra o alvo com a mira travada.',108:'Aprisionado',
109:r'O Pokémon está aprisionado e sofre dano\na cada turno.',
111:r'O Pokémon resiste a ataques por dois turnos,\ndepois contra-ataca causando o dobro\ndo dano recebido.',
113:r'O Pokémon ataca furiosamente por dois a\ntrês turnos. Depois, fica confuso.',
115:r'O Pokémon ataca furiosamente por dois a\ntrês turnos. Depois, fica confuso.',
117:r'O Pokémon ataca furiosamente por dois a\ntrês turnos. Depois, fica confuso.',
118:'Gravemente envenenado',
119:r'O Pokémon está gravemente envenenado.\nO dano causado pelo veneno\npiora a cada turno.',120:'Ataque futuro',
121:r'Dois turnos após o uso do golpe,\no Pokémon recebe dano.',
123:r'O Pokémon ataca fazendo uma algazarra por\ntrês turnos. Durante esse tempo, nenhum\nPokémon consegue dormir.',
125:r'O Pokémon se envolve num véu de água.\nEle recupera um pouco de PS a cada turno.',
127:r'A Velocidade do Pokémon aumenta muito.\nEle também fica mais leve.',
129:r'O Pokémon é derrubado\nno chao.',131:'O Pokémon nao pode fugir durante este turno.',
132:'Arco-íris',133:r'Aumenta a chance de ocorrerem efeitos\nadicionais.\n',
134:'Pantano',135:'Reduz a Velocidade para 1/4.',136:'Mar de fogo',
137:r'Causa dano a cada turno a Pokémon\nque nao sejam do tipo Fogo.',138:'Sol intenso',
139:r'Luz solar extremamente intensa.\nAumenta o poder dos golpes de Fogo e\nprotege os Pokémon de golpes de Água.',140:'Chuva forte',
141:r'Chuva forte.\nAumenta o poder dos golpes de Água e\nprotege os Pokémon de golpes de Fogo.',142:'Ventos fortes',
143:r'Ventos fortes.\nReduz o poder de golpes supereficazes\ncontra Pokémon do tipo Voador.',
145:r'Pokémon no chao nao sao atingidos por golpes\nprioritários por cinco turnos.\nAumenta o poder dos golpes Psíquicos.',
147:r'O Pokémon nao pode usar golpes que\nproduzem som por dois turnos.',
149:r'Reduz pela metade o poder de ataques\nespeciais e físicos por cinco turnos.',
151:r'O golpe no turno seguinte ao uso de\n{Laser Focus} sempre causa acerto crítico.',
}
name_ids=[10,12,14,16,18,20,28,32,36,38,40,42,44,48,52,54,56,58,60,62,64,66,68,70,72,74,76,78,80,82,84,86,88,90,92,94,96,98,100,102,104,106,110,112,114,116,122,124,126,128,130,144,146,148,150]
rows=read(bank_path('game_text',16))['records']
for i in name_ids:T[i]=move(rows[i]['source'])
def expand(t):
    return re.sub(r'\{([^}]+)\}',lambda m:ability['Levitate'] if m[1]=='Levitate' else move(m[1]),t)
T={i:expand(t) for i,t in T.items()}

U={0:'[VAR PKNICK(0000)] está sem energia para batalhar!',1:'[VAR PKNICK(0000)] já foi escolhido!',
2:'Comunicando. Aguarde...',16:'PS',17:'Ataque',18:'Defesa',19:'Atq. Esp.',20:'Def. Esp.',21:'Velocidade',
28:'Local',30:'Classificacao',32:'Turno n. [VAR NUM1(0000)]',33:'Ataque',34:'Defesa',35:'Atq. Esp.',
36:'Def. Esp.',37:'Velocidade',38:'Precisao',39:'Evasao',52:'Número de turnos atual',53:'Turno n. [VAR NUM3(0000)]'}

def main():
    totals={}
    for bank,targets in [(16,T),(18,U)]:
        rows=read(bank_path('game_text',bank))['records'];updates=[]
        for i,t in targets.items():
            r=rows[i];t=normalize_text(t)
            a=parse_string(r['source']);b=parse_string(t)
            assert control_signature(a)==control_signature(b),(bank,i)
            assert r['source'].count(r'\n')==t.count(r'\n'),(bank,i)
            inspect_branches(b)
            updates.append({'id':i,'source':r['source'],'target':t})
        apply('game_text',bank,updates);totals[bank]=len(updates)
    rows=read(bank_path('game_text',18))['records']
    ids=[3,5,6,7,8,14,15,22,23,24,25,26,27,29,31,54]
    apply('game_text',18,[{'id':i,'source':rows[i]['source'],'target':rows[i]['source'],'status':'preserved',
       'reason':'Variável, formato numérico ou símbolo de interface; sem texto fixo traduzível.'} for i in ids])
    bank18=read(bank_path('game_text',18))
    if bank18['records'][4]['status']=='pending':
        assert bank18['records'][4]['source']=='l'
        bank18['records'][4]['reason']="Literal 'l' entre variável de apelido e campos numéricos. Pode ser rótulo ou glifo de interface; função ainda não comprovada, sem tradução ou classificação automática como dado técnico."
        write(bank_path('game_text',18),bank18)
    write(ROOT/'reports/battle_conditions_draft.json',{'translated':totals,'ui_preserved':ids,
        'pending_literal':'game_text/18/4: letra l; função não comprovada, mantida pendente.',
        'source_semantics':'Mantidos números e efeitos originais, inclusive Mud Sport reduz pela metade conforme o texto da versão, sem alterar para mecânica externa.',
        'runtime_tested':False,'independent_review':False})
    print(totals)
if __name__=='__main__':main()
