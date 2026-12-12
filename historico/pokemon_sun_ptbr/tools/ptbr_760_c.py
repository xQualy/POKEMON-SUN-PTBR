from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
t={}
for i,x in enumerate(['pelo GTS','pela Troca Surpresa','pela batalha no Ponto de Batalha','pela Troca por conexao','pela Batalha por conexao','pela Conexao Rápida!']):
    t[213+2*i]=r'@\c\nValeu '+x+(r'\c' if i==5 else '!')+r'\nVim me divertir em @.'
d='@/@/20@'
for i,x in enumerate(['Individuais','em Dupla','Múltiplas']*2):
    t[265+i*2]='Disputei '+('Super' if i>2 else '')+'Batalhas '+x+r'\nna Árvore de Batalha em '+d+r'.\c\nPerdi na batalha nº @.'
for i,x in enumerate(['Individual','em Dupla','Múltipla','Real']):
    t[307+2*i]='Disputei uma Batalha '+x+r'\npor conexao em '+d+'.'
    t[363+2*i]='Vi um Vídeo de Batalha de uma Batalha'+r'\n'+x+' em '+d+'.'
    if i<2:
        t[293+2*i]='Disputei uma Batalha por Pontos ('+x+r')\nno Ponto de Batalha em '+d+r'.\c\nMinha pontuacao chegou a @.'
        for j,y in enumerate(['Online','Amistosa']):
            t[297+2*i+4*j]='Disputei uma Batalha '+x+r' em uma\nCompeticao '+y+' em '+d+'.'
    if i!=2:t[287+2*min(i,2)]='Disputei uma Batalha Livre ('+x+r')\nno Ponto de Batalha em '+d+'.'
for i,x in enumerate(['Normal','Super','Hiper','Mestre']):
    t[325+2*i]='Encarei a categoria '+x+r' da Batalha Real\ncom @ em '+d+'.'
for i,x in enumerate(['dos Feijoes','da Fartura','da Aventura','do Treino','do Descanso']):
    t[349+2*i]='Fui à Ilha '+x+' em '+d+'.'
for i,x in enumerate(['sushi Turbilhao','parfait Vanillite','macarrao Tamato','Eggant ao molho de pimenta','lámen de Hoenn','salada Rindo','omelete Chansey','pizza de queijo Miltank','bife Desmantelar']):
    t[371+2*i]='Comi '+x+r'\nno Bufê de Batalha em '+d+'.'
entries(760,'\n'.join(f'{i},{i+1} '+x for i,x in t.items()))
