from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
t={}
stats=['o Ataque','a Defesa','o At. Esp.','a Def. Esp.','a Velocidade']
for j,x in enumerate([' um pouco',' muito','']):
    for i,s in enumerate(stats):
        t[18+5*j+i]=s[0].upper()+s[1:]+r' base de @\naumentou'+x+'!'
    for i,s in enumerate(['os PS',stats[0],stats[1],stats[4],stats[2],stats[3]]):
        num=38+6*j+i
        t[num]=s[0].upper()+s[1:]+r' base de @\n'+('caíram' if not i else 'caiu')+x+'.'+(r'\c' if num==40 else '')+r'\nMas a amizade aumentou'+(' um pouco.' if not j else ' muito.')
for i,x in enumerate(['um nível','dois níveis','tres níveis','quatro níveis','cinco níveis']):t[33+i]='@ subiu '+x+'!'
for i,x in enumerate([' um pouco','',' muito']):t[56+i]='A amizade de @ aumentou'+x+'.'
for i,x in enumerate('Normal Fogo Água Elétrico Planta Gelo Lutador Venenoso Terrestre Voador Psíquico Inseto Pedra Fantasma Dragao Sombrio Aco Fada'.split()):t[173+i]='Golpe do tipo '+x
entries(760,'\n'.join(str(i)+' '+x for i,x in t.items()))
