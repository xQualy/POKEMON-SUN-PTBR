"""Manually authored item terms, with explicit singular/plural and checked family IDs.

Only Game Text36--38; secondary glossary records editorial vs attested provenance.
No sentence replacement. Dynamic inflection is fully regenerated using the codec.
"""
from workbench import ROOT,read,write,bank_path,apply
from text_policy import normalize_text
from text_codec import make_branch,parse_string,inspect_branches,control_signature
import re

TERMS = '''
0|Nenhum|Nenhum
1|Bola Mestra|Bolas Mestras
2|Ultra Bola|Ultra Bolas
3|Grande Bola|Grandes Bolas
4|Poké Bola|Poké Bolas
5|Bola Safári|Bolas Safári
6|Bola Rede|Bolas Rede
7|Bola Mergulho|Bolas Mergulho
8|Bola Ninho|Bolas Ninho
9|Bola Repetição|Bolas Repetição
10|Bola Tempo|Bolas Tempo
11|Bola Luxo|Bolas Luxo
12|Bola Presenteada|Bolas Presenteadas
13|Bola Crepúsculo|Bolas Crepúsculo
14|Bola Cura|Bolas Cura
15|Bola Rápida|Bolas Rápidas
16|Bola Preciosa|Bolas Preciosas
17|Poção|Poções
18|Antídoto|Antídotos
19|Antiqueimadura|Antiqueimaduras
20|Anticongelante|Anticongelantes
21|Despertador|Despertadores
22|Antiparalisia|Antiparalisias
23|Restauração Total|Restaurações Totais
24|Poção Máxima|Poções Máximas
25|Hiperpoção|Hiperpoções
26|Superpoção|Superpoções
27|Cura Total|Curas Totais
28|Reviver|Reviveres
29|Máximo Reviver|Máximos Reviveres
30|Água Fresca|Águas Frescas
31|Refrigerante|Refrigerantes
32|Limonada|Limonadas
33|Leite Moomoo|Leites Moomoo
34|Pó de Energia|Pós de Energia
35|Raiz de Energia|Raízes de Energia
36|Pó de Cura|Pós de Cura
37|Erva Revitalizante|Ervas Revitalizantes
38|Éter|Éteres
39|Éter Máximo|Éteres Máximos
40|Elixir|Elixires
41|Elixir Máximo|Elixires Máximos
42|Biscoito de Lava|Biscoitos de Lava
43|Suco de Fruta|Sucos de Fruta
44|Cinza Sagrada|Cinzas Sagradas
45|Aumento de PS|Aumentos de PS
46|Proteína|Proteínas
47|Ferro|Ferros
48|Carboidrato|Carboidratos
49|Cálcio|Cálcios
50|Doce Raro|Doces Raros
51|Aumento de PP|Aumentos de PP
52|Zinco|Zincos
53|PP Máximo|PP Máximos
54|Bolo Antigo|Bolos Antigos
55|Guarda Especial|Guardas Especiais
56|Crítico Certo|Críticos Certos
57|Ataque X|Ataques X
58|Defesa X|Defesas X
59|Velocidade X|Velocidades X
60|Precisão X|Precisões X
61|Atq. Esp. X|Atq. Esp. X
62|Def. Esp. X|Def. Esp. X
63|Pokéboneco|Pokébonecos
64|Cauda Fofa|Caudas Fofas
65|Flauta Azul|Flautas Azuis
66|Flauta Amarela|Flautas Amarelas
67|Flauta Vermelha|Flautas Vermelhas
68|Flauta Preta|Flautas Pretas
69|Flauta Branca|Flautas Brancas
70|Sal da Maré|Sais da Maré
71|Concha da Maré|Conchas da Maré
72|Fragmento Vermelho|Fragmentos Vermelhos
73|Fragmento Azul|Fragmentos Azuis
74|Fragmento Amarelo|Fragmentos Amarelos
75|Fragmento Verde|Fragmentos Verdes
76|Super-Repelente|Super-Repelentes
77|Repelente Máximo|Repelentes Máximos
78|Corda de Fuga|Cordas de Fuga
79|Repelente|Repelentes
80|Pedra Solar|Pedras Solares
81|Pedra da Lua|Pedras da Lua
82|Pedra de Fogo|Pedras de Fogo
83|Pedra do Trovão|Pedras do Trovão
84|Pedra da Água|Pedras da Água
85|Pedra da Folha|Pedras da Folha
86|Cogumelo Pequeno|Cogumelos Pequenos
87|Cogumelo Grande|Cogumelos Grandes
88|Pérola|Pérolas
89|Pérola Grande|Pérolas Grandes
90|Poeira Estelar|Poeiras Estelares
91|Pedaço de Estrela|Pedaços de Estrela
92|Pepita|Pepitas
93|Escama Coração|Escamas Coração
94|Mel|Méis
95|Adubo de Crescimento|Adubos de Crescimento
96|Adubo Úmido|Adubos Úmidos
97|Adubo Estável|Adubos Estáveis
98|Adubo Pegajoso|Adubos Pegajosos
99|Fóssil Raiz|Fósseis Raiz
100|Fóssil Garra|Fósseis Garra
101|Fóssil Helix|Fósseis Helix
102|Fóssil Domo|Fósseis Domo
103|Âmbar Antigo|Âmbares Antigos
104|Fóssil Armadura|Fósseis Armadura
105|Fóssil Crânio|Fósseis Crânio
106|Osso Raro|Ossos Raros
107|Pedra Brilhante|Pedras Brilhantes
108|Pedra do Crepúsculo|Pedras do Crepúsculo
109|Pedra da Alvorada|Pedras da Alvorada
110|Pedra Oval|Pedras Ovais
111|Pedra Angular Ímpar|Pedras Angulares Ímpares
112|Orbe Griseoso|Orbes Griseosos
116|Disco de Água|Discos de Água
117|Disco de Choque|Discos de Choque
118|Disco de Chama|Discos de Chama
119|Disco de Gelo|Discos de Gelo
134|Doce Coração|Doces Coração
135|Orbe Adamante|Orbes Adamantes
136|Orbe Lustroso|Orbes Lustrosos
137|Carta de Saudação|Cartas de Saudação
138|Carta Favorita|Cartas Favoritas
139|Carta de Convite|Cartas de Convite
140|Carta de Agradecimento|Cartas de Agradecimento
141|Carta de Consulta|Cartas de Consulta
142|Carta de Preferências|Cartas de Preferências
143|Carta de Resposta|Cartas de Resposta
144|Carta Ponte S|Cartas Ponte S
145|Carta Ponte D|Cartas Ponte D
146|Carta Ponte T|Cartas Ponte T
147|Carta Ponte V|Cartas Ponte V
148|Carta Ponte M|Cartas Ponte M
213|Pó Brilhante|Pós Brilhantes
214|Erva Branca|Ervas Brancas
215|Bracelete Macho|Braceletes Macho
216|Compart. Exp.|Compart. Exp.
217|Garra Rápida|Garras Rápidas
218|Sino Calmante|Sinos Calmantes
219|Erva Mental|Ervas Mentais
220|Faixa da Escolha|Faixas da Escolha
221|Pedra do Rei|Pedras do Rei
222|Pó de Prata|Pós de Prata
223|Moeda Amuleto|Moedas Amuleto
224|Amuleto Purificador|Amuletos Purificadores
225|Orvalho da Alma|Orvalhos da Alma
226|Dente Abissal|Dentes Abissais
227|Escama Abissal|Escamas Abissais
228|Bola de Fumaça|Bolas de Fumaça
229|Pedra Eterna|Pedras Eternas
230|Faixa do Foco|Faixas do Foco
231|Ovo da Sorte|Ovos da Sorte
232|Lente de Mira|Lentes de Mira
233|Revestimento Metálico|Revestimentos Metálicos
234|Sobras|Sobras
235|Escama de Dragão|Escamas de Dragão
236|Esfera de Luz|Esferas de Luz
237|Areia Fina|Areias Finas
238|Pedra Dura|Pedras Duras
239|Semente Milagrosa|Sementes Milagrosas
240|Óculos Escuros|Óculos Escuros
241|Faixa Preta|Faixas Pretas
242|Ímã|Ímãs
243|Água Mística|Águas Místicas
244|Bico Afiado|Bicos Afiados
245|Farpa Venenosa|Farpas Venenosas
246|Gelo Eterno|Gelos Eternos
247|Amuleto Mágico|Amuletos Mágicos
248|Colher Torcida|Colheres Torcidas
249|Carvão|Carvões
250|Presa de Dragão|Presas de Dragão
251|Lenço de Seda|Lenços de Seda
252|Melhora|Melhoras
253|Sino de Concha|Sinos de Concha
254|Incenso Marinho|Incensos Marinhos
255|Incenso Relaxante|Incensos Relaxantes
256|Soco da Sorte|Socos da Sorte
257|Pó de Metal|Pós de Metal
258|Osso Grosso|Ossos Grossos
259|Galho|Galhos
260|Lenço Vermelho|Lenços Vermelhos
261|Lenço Azul|Lenços Azuis
262|Lenço Rosa|Lenços Rosa
263|Lenço Verde|Lenços Verdes
264|Lenço Amarelo|Lenços Amarelos
265|Lente Ampla|Lentes Amplas
266|Faixa Muscular|Faixas Musculares
267|Óculos Sábios|Óculos Sábios
268|Cinto Especialista|Cintos Especialistas
269|Argila Leve|Argilas Leves
270|Orbe da Vida|Orbes da Vida
271|Erva de Poder|Ervas de Poder
272|Orbe Tóxico|Orbes Tóxicos
273|Orbe Flamejante|Orbes Flamejantes
274|Pó Veloz|Pós Velozes
275|Faixa de Foco|Faixas de Foco
276|Lente de Aumento|Lentes de Aumento
277|Metrônomo|Metrônomos
278|Bola de Ferro|Bolas de Ferro
279|Cauda Lenta|Caudas Lentas
280|Laço do Destino|Laços do Destino
281|Lodo Negro|Lodos Negros
282|Rocha Gelada|Rochas Geladas
283|Rocha Lisa|Rochas Lisas
284|Rocha Quente|Rochas Quentes
285|Rocha Úmida|Rochas Úmidas
286|Garra Firme|Garras Firmes
287|Lenço da Escolha|Lenços da Escolha
288|Farpa Aderente|Farpas Aderentes
289|Braçadeira de Poder|Braçadeiras de Poder
290|Cinto de Poder|Cintos de Poder
291|Lente de Poder|Lentes de Poder
292|Faixa de Poder|Faixas de Poder
293|Tornozeleira de Poder|Tornozeleiras de Poder
294|Peso de Poder|Pesos de Poder
295|Casca Trocada|Cascas Trocadas
296|Raiz Grande|Raízes Grandes
297|Óculos da Escolha|Óculos da Escolha
298|Placa da Chama|Placas da Chama
299|Placa do Respingo|Placas do Respingo
300|Placa do Raio|Placas do Raio
301|Placa da Pradaria|Placas da Pradaria
302|Placa do Gelo|Placas do Gelo
303|Placa do Punho|Placas do Punho
304|Placa Tóxica|Placas Tóxicas
305|Placa da Terra|Placas da Terra
306|Placa do Céu|Placas do Céu
307|Placa da Mente|Placas da Mente
308|Placa do Inseto|Placas do Inseto
309|Placa da Pedra|Placas da Pedra
310|Placa Assombrosa|Placas Assombrosas
311|Placa do Dragão|Placas do Dragão
312|Placa do Pavor|Placas do Pavor
313|Placa de Ferro|Placas de Ferro
314|Incenso Ímpar|Incensos Ímpares
315|Incenso de Pedra|Incensos de Pedra
316|Incenso da Saciedade|Incensos da Saciedade
317|Incenso das Ondas|Incensos das Ondas
318|Incenso de Rosa|Incensos de Rosa
319|Incenso da Sorte|Incensos da Sorte
320|Incenso Puro|Incensos Puros
321|Protetor|Protetores
322|Eletrizador|Eletrizadores
323|Magmarizador|Magmarizadores
324|Disco Duvidoso|Discos Duvidosos
325|Pano do Ceifador|Panos do Ceifador
326|Garra Navalha|Garras Navalha
327|Presa Navalha|Presas Navalha
'''

def authored_table(text):
    out={}
    for line in text.strip().splitlines():
        i,singular,plural=line.split('|')
        assert int(i) not in out
        out[int(i)]=(singular,plural)
    return out

def main():
    terms=authored_table(TERMS)
    # Supplementary tables are authored in ID ranges, never applied to prose.
    for p in sorted((ROOT/'references/item_terms').glob('*.tsv')):
        extra=authored_table(p.read_text(encoding='utf-8'))
        assert not set(extra)&set(terms),p
        terms.update(extra)
    originals={b:read(bank_path('game_text',b)) for b in (36,37,38)}
    for i in range(328,420):
        assert originals[36]['records'][i]['source']==f'TM{i-327:02}'
        terms[i]=(f'MT{i-327:02}',f'MTs{i-327:02}')
    for i in range(420,426):
        assert originals[36]['records'][i]['source']==f'HM{i-419:02}'
        terms[i]=(f'MO{i-419:02}',f'MOs{i-419:02}')
    for i in range(505,532):
        assert originals[36]['records'][i]['source']==f'Data Card {i-504:02}'
        terms[i]=(f'Cartão de Dados {i-504:02}',f'Cartões de Dados {i-504:02}')
    for i,num in ((618,93),(619,94),(620,95),(690,96),(691,97),(692,98),(693,99),(694,100)):
        assert originals[36]['records'][i]['source']==f'TM{num:02}'
        terms[i]=(f'MT{num:02}',f'MTs{num:02}')
    assert originals[36]['records'][737]['source']=='HM07'
    terms[737]=('MO07','MOs07')
    # English placeholder slots, verified individually in the complete name inventory.
    for r in originals[36]['records']:
        if r['source']=='???':terms[r['id']]=('???','???')
    preserved_names=set()
    for start,end in ((656,685),(752,764),(767,770),(776,794),(798,836)):
        for i in range(start,end+1):
            src=originals[36]['records'][i]['source']
            assert re.fullmatch(r'[A-Za-z]+(?:ite|inite|nite|zite)(?: [XY])?|[A-Za-z]+ Z',src), (i,src)
            preserved_names.add(i)
            # Proper gemstone names: plural morphology attested in corresponding source;
            # Z proper names remain invariant in PT after quantities.
            terms[i]=(src,src if src.endswith(' Z') else originals[37]['records'][i]['source'])
    for i in (466,621,626):
        src=originals[36]['records'][i]['source'];preserved_names.add(i)
        terms[i]=(src,originals[37]['records'][i]['source'])
    updates={b:[] for b in originals}; entries=[]
    go_en=read(ROOT/'references/pogo_names/en.json')['data'];go_pt=read(ROOT/'references/pogo_names/pt.json')['data']
    go_en=dict(zip(go_en[::2],go_en[1::2]));go_pt=dict(zip(go_pt[::2],go_pt[1::2]))
    for i,(sg,pl) in sorted(terms.items()):
        sg,pl=normalize_text(sg),normalize_text(pl)
        en=originals[36]['records'][i]['source']
        branch_orig=originals[38]['records'][i]['source']
        branches=inspect_branches(parse_string(branch_orig))
        assert len(branches)==1 and branches[0]['selector']==0xFE,(i,branches)
        # Entire alternative keeps Portuguese agreement (both noun and adjective).
        branch=make_branch('NUMBRNCH',0xFE,sg,pl)
        assert control_signature(parse_string(branch))==control_signature(parse_string(branch_orig))
        reason='Nome próprio de pedra/dispositivo mantido; flexão portuguesa documentada.' if i in preserved_names else ('Marcador original de posição de item não usada.' if en=='???' else 'Termo e flexões escritos individualmente; revisão independente e largura em tela pendentes.')
        for b,tgt in ((36,sg),(37,pl),(38,branch)):
            r=originals[b]['records'][i]
            status='preserved' if (i in preserved_names or en=='???') and tgt==r['source'] else 'translated'
            updates[b].append({'id':i,'source':r['source'],'target':tgt,'status':status,'reason':reason})
        evidence=[k for k,v in go_en.items() if v==en and k.startswith('item_') and k.endswith('_name') and normalize_text(go_pt.get(k,''))==sg]
        entries.append({'id':i,'en':en,'pt':sg,'plural_pt':pl,'origin':'community_extracted_official_game' if evidence else ('preserved_proper_name' if i in preserved_names else 'technical_placeholder' if en=='???' else 'editorial'), 'sources':evidence,'review_status':'pending_independent_review'})
    for b,rows in updates.items():apply('game_text',b,rows)
    write(ROOT/'glossary_items.json',{'language':'pt-BR','scope':'Game Text 36--38; no indiscriminate prose replacement','sources':{'pogo':'Retained PokeMiners en.json/pt.json, references/pogo_names/commit.txt. Community extraction of official game text, not publisher-hosted evidence.','master_ball':'https://pokemongo.com/pt-BR/news/masterball','rare_candy':'https://pokemongo.com/pt-BR/news/pokemon-30th-anniversary'},'notes':['Only terms exactly matched by item key are marked GO attested.','Other translations are editorial; all require independent linguistic review.','Moomoo Milk = Leite Moomoo editorial, retaining current story term.','No linguistic reference changes mechanics or numbers of Pokemon Sun.','Game charset policy applied before computing branch lengths.'],'entries':entries})
    write(ROOT/'reports/item_names_translation.json',{'entries_per_bank':len(terms),'remaining_ids':[r['id'] for r in originals[36]['records'] if r['id'] not in terms],'controls_checked':len(terms),'independently_reviewed':False})
    print('item names/flexions drafted:',len(terms),'per bank; remaining:',921-len(terms))

if __name__=='__main__':main()
