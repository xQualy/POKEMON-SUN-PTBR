"""Manual translations of battle-party UI and seven source announcement exceptions."""
from workbench import apply,read,bank_path,ROOT,write

exceptions={
2798:(r'The opposing [VAR PKNAME(0000)] used\nSoul-Stealing 7-Star Strike!',r'O [VAR PKNAME(0000)] adversário usou\nGolpe Rouba-alma de 7 Estrelas!'),
2852:('[VAR PKNAME(0000)] used Z-Sunsteel Striker!','[VAR PKNAME(0000)] usou Ataque Solaraco Z!'),
2853:('The wild [VAR PKNAME(0000)] used Z-Sunsteel Striker!','O [VAR PKNAME(0000)] selvagem usou Ataque Solaraco Z!'),
2854:('The opposing [VAR PKNAME(0000)] used Z-Sunsteel Striker!','O [VAR PKNAME(0000)] adversário usou Ataque Solaraco Z!'),
2855:('Totem [VAR PKNAME(0000)] used Z-Sunsteel Striker!','O [VAR PKNAME(0000)] Totem usou Ataque Solaraco Z!'),
2877:(r'The wild [VAR PKNAME(0000)] used\n10,000,000 Volt Thunderbolt!',r'O [VAR PKNAME(0000)] selvagem usou\nRelampago de 10.000.000 Volts!'),
2878:(r'The opposing [VAR PKNAME(0000)] used\n10,000,000 Volt Thunderbolt!',r'O [VAR PKNAME(0000)] adversário usou\nRelampago de 10.000.000 Volts!'),
}
apply('game_text',14,[{'id':i,'source':s,'target':t,'status':'reviewed','reviewed_by':'root',
 'reason':'Exceção revisada individualmente: quebra de linha preservada ou erro Striker do original corrigido conforme o golpe713 da tabela113. Não altera mecânica.'} for i,(s,t) in exceptions.items()])

targets={
7:'Adversários',19:'PS',20:'Ataque',21:'Defesa',22:'Atq. Esp.',23:'Def. Esp.',24:'Velocidade',
27:'Trocar',28:'Em batalha',29:'Fora de combate',30:'Do parceiro',31:'Aguardando',
32:'Restaurar',33:'Resumo',34:'Categoria',35:'Poder',36:'Precisão',37:'Evasão',
38:'Não há golpes disponíveis.',39:'Escolha um Pokémon.',40:'Usar em qual Pokémon?',
41:'Com qual Pokémon deseja batalhar?',43:'[VAR PKNICK(0001)] já está em batalha!',
44:'[VAR PKNICK(0001)] está sem energia para batalhar!',45:'Você não pode decidir pelo seu parceiro!',
46:'[VAR PKNICK(0001)] não pode sair da batalha!',47:'[VAR PKNICK(0001)] já foi escolhido.',
48:'Um Ovo não pode batalhar!',49:'Deseja restaurar os PP de qual golpe?',50:'Esquecer este golpe',
51:'Voltar à seleção de golpes',52:'Desistir de aprender o golpe',53:'Restaurar PS/PP',
54:'Curar condições',55:'Poké Bolas',56:'Itens de batalha',57:'Usar',
58:r'Não dá! Só é possível mirar\nquando há apenas um Pokémon!',59:'Não há mais espaço no PC!',
60:'Não é possível mirar sem se concentrar!',
61:r'Não dá! Não é possível mirar\nem um Pokémon que você não consegue ver!',
62:r'Não é possível usar o item em [VAR PKNICK(0000)]\npor causa dos efeitos de [VAR MOVE(0001)]!',
63:r'Não! Você só poderá capturar Pokémon\ndepois de terminar a prova!',
65:r'As palavras de Kukui ecoaram...\n[VAR TRNAME(0000)]! Tudo tem hora e lugar,\r\nmas agora não dá, parceiro!',
66:r'Não é permitido lançar Poké Bolas\nna área de conservação!',
67:'Vazio',68:'Sim',69:'Não',70:'Trocar Pokémon',71:'Continuar batalhando',72:'Usar próximo Pokémon',
73:'Fugir',74:'Esquecer um golpe',75:'Manter os golpes!',76:'Onde deseja usar?',78:'Direita',79:'Esquerda',
87:'Pontuação:',89:'L+A: ver golpe',90:'Cuidar',91:'Comunicando. Aguarde...',
94:'Turno anterior',95:'Próximo turno',96:r'Avançando o vídeo...\nAguarde um momento.',
97:r'Parando o vídeo...\nAguarde.',101:'Efeito Z: aumenta a chance de acerto crítico',
123:'Efeito Z: atributos ↑',124:'Efeito Z: atributos ↑↑',125:'Efeito Z: atributos ↑↑↑',
126:'Efeito Z: redefine os atributos',127:'Efeito Z: restaura PS',
128:'Efeito Z: restaura os PS de quem entrar',129:'Efeito Z: centro das atenções',
130:'Efeito Z: muda de acordo com o tipo',
}
stats=[('Attack','Ataque'),('Defense','Defesa'),('Special Attack','Atq. Esp.'),('Special Defense','Def. Esp.'),
       ('Speed','Velocidade'),('Accuracy','Precisão'),('Evasiveness','Evasão')]
b=read(bank_path('game_text',12))
for count in (1,2,3):
    for n,(en,pt) in enumerate(stats):
        i=102+(count-1)*7+n
        assert b['records'][i]['source']==f'Z-Power Effect: {en} '+('↑'*count)
        targets[i]=f'Efeito Z: {pt} '+('↑'*count)
apply('game_text',12,[{'id':i,'target':t} for i,t in targets.items()])
ids=[0,1,2,3,4,5,6,8,9,12,13,14,15,16,17,18,80,81,82,84,85,86,88,92,93]
apply('game_text',12,[{'id':i,'target':b['records'][i]['source'],'status':'preserved',
 'reason':'Variável, símbolo, PP ou formato numérico da interface; sem palavra fixa traduzível.'} for i in ids])
write(ROOT/'reports/announcement_exceptions.json',{'reviewed_ids':list(exceptions),
 'original_typo':'Z-Sunsteel Striker em14/2852–2855; corresponde ao golpe713 Sunsteel Strike, mantido como tal.',
 'line_breaks_preserved':[2798,2877,2878]})
print('Battle party UI drafted and seven announcement exceptions reviewed.')
