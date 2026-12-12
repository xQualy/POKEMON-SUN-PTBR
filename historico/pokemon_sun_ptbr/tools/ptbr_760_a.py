from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
entries(760,r'''
0 O que deseja fazer?
1 Voce entregou @ MF.
2 Voce já pode usar esta mensagem:\n@
3 @ entrou na casa mal-assombrada\ncom um pouquinho de medo!
4 ...\c\n*rum rum crás*\n*rum rum tum*\c\n... ... ...
5 ...\c\n*rum rum crás*\n*rum rum tum tum tum*\c\n*rum rum crás*\n*rum rum tum*\c\n...
6 ...\c\n*rum rum crás*\n*rum rum tum tum tum*\c\n*rum rum crás*\n*rum rum tum tum tum*\c\n*rum rum crás*\n*rum rum tum*\c\n...
7 @ voltou com cara de surpresa!
8 @ voltou todo feliz!
9 @ voltou com cara de quem se divertiu!
10 @ trouxe @{um Pokéfeijao|Pokéfeijoes}.\c\n@ obteve\n@ @{Pokéfeijao Estampado|Pokéfeijoes Estampados}!
11 Hm?\c\nParece que @ encontrou algo.
12 @ está com\n@@.
13 Escolha o Pokémon que vai brincar.
14 Nao dá para escolher um Pokémon que\ndesmaiou ou para o qual a brincadeira\r\nnao terá efeito.
15 Escolha o Pokémon que vai comer.
16 Nao dá para escolher um Pokémon que\ndesmaiou ou para o qual a refeicao\r\nnao terá efeito.
17 ...\c\n*nhac nhac glup*\n*nhac nhac glup*\c\n@ adorou o sabor!
59 Voce usou Frutas para tingir a peca\nde @!\c\nEstas Frutas foram retiradas da Bolsa:\n@ @@,\r\n@ @@ e\r\n@ @@.
60,61 =
64,65 @\c\nBoas-vindas a @@,\n@!\c\n@ recomenda muito este lugar.
66,67 Boas-vindas a @@,\n@!
70,71 Volte sempre.
74,75 Vou receber suas Moedas Festival.
78,79 E o resultado é...\c\n...
80,81 Já encerramos por hoje.\nVolte amanha.
82,83 Parabéns! Voce ganhou o premio nº @,\n@@!
84,85 Voce ganhou o premio nº @,\n@@!
86,87 Que sorte!\c\nParabéns!\nVoce pode tirar mais um bilhete de loteria.
88,89 Veja nossas amostras.
90,91 Voce nao tem nenhuma peca que possamos\ntingir. Volte quando tiver uma peca branca.
92,93 Quer ouvir de novo a última previsao\nque fiz para voce?
94,95 Sua sorte de hoje é...\c\nVoce pode ter um pouco de sorte em\n@.
96,97 Sua sorte de hoje é...\c\nVoce pode ter sorte em\n@.
98,99 Sua sorte de hoje é...\c\nVoce pode ter muita sorte em\n@.
100,101 Voce tem @ MF.\c\nCobro @ MF pelo servico.\nTudo bem?
102,103 Cobro @ pelo servico, mas parece que\nvoce nao tem Moedas Festival suficientes.
104,105 Vou ler a sua sorte.\c\n...
106,107 Esta frase vai trazer sorte para voce!\n@@@
108,109 Escolha um Pokémon para participar.
110,111 Voce tem @ MF.\c\nA entrada custa @ MF.\nTudo bem?
112,113 A entrada custa @ MF, mas parece que\nvoce nao tem Moedas Festival suficientes.
114,115 Que cor quer criar com Frutas?
116,117 Para tingir uma peca de @,\nvou precisar de @ @@,\r\n@ @@ e\r\n@ @@. Tudo bem?
118,119 Faltam estas Frutas para tingir\numa peca de @:\c\n@ × @\n@ × @\r\n@ × @
120,121 Faltam estas Frutas para tingir\numa peca de @:\c\n@ × @\n@ × @
122,123 Voce precisa de mais @ @\npara tingir uma peca de @.
124,125 Aqui voce pode tirar um bilhete de loteria\ne ganhar um item como premio.
126,127 Aqui seu Pokémon pode brincar e treinar!\nA entrada é paga em Moedas Festival.
128,129 Vamos levar seu Pokémon para uma\naventura emocionante!\c\nA entrada é paga em Moedas Festival.
130,131 Seu Pokémon pode fazer uma refeicao aqui.\nO pagamento é em Moedas Festival.
132,133 Aqui voce pode trocar Moedas Festival\npor itens.
134,135 Posso indicar uma atividade para voce fazer\nna Praca Festival. Cobro em MF por esse\r\nservico.
136,137 Aqui tingimos suas pecas brancas.\c\nVoce pode mudar a cor das pecas tingidas\nquantas vezes quiser. Aproveite para\r\nexperimentar várias cores!\c\nCom Frutas, também podemos criar cores\nque normalmente nao temos.
138 Como voce tem passado?
139 Adorei sua roupa!
140 =
141 Deixe eu ver como voce está se saindo.
142 Vou te cadastrar como VIP!
143 Conhece algum lugar legal?
144 Encomendar
145 Nao, valeu
146 Pedir indicacao
147 =
148 Comprar
149 Brincar
150 Fazer uma refeicao
151 Tirar um bilhete
152 Tingir
153 Tingir com Frutas
154 Ler minha sorte
155 Aceitar o desafio
156 Informacoes
157 Recomendar
158 Tchau
159 Brincar
160 Sair
161 Voltar
162 O que sao missoes?
163 Como participo de uma missao?
164 Sobre os Ingressos Festival
165 Ótimo!
166 Podia ser melhor
167 =
168 Ver seu recorde
169 Conheco alguém assim.
170 Nao conheco ninguém assim.
171 Claro
172 Sem interesse
191 Fugir
192 Fantástico!
193 Hmmm...
194 =
195 Vou bater um papo!
196 Nao faco ideia.
197 Nao sei.
198 Alto
199 Baixo
200 Médio
201 Comunicar
202 Sim
203 Nao
204 @{Ele|Ela} é @, uma das suas visitas.
205 @{Ele|Ela} é @, da sua lista VIP.
206 Veio um fa brincar aqui!
207 Antes de ir, deixo esta mensagem.\n@
208 Antes de ir, deixo esta mensagem.\n@
209 @\c\nEu estava aqui por perto e vim me\ndivertir em @.
''','story_text')
