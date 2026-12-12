from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
from ptbr_series import series
import re
t={}
for i in range(20):
    h=['Ao conhecer alguém','Ao se emocionar','Ao se despedir','Ao se decepcionar','Seu segredo'][i%10//2]
    a='Escolha a mensagem que deseja enviar.' if i%2 else 'Escolha uma categoria para selecionar uma frase.'
    b='Seu segredo atual:' if i%10>=8 else 'Sua mensagem atual:'
    t[i]=h+r'\n'+a+r'\n'+b+r'\n“@”'+(' ★' if i>=10 else '')+r'\nVocê escolheu a categoria\n@.'
entries(88,'\n'.join(str(i)+' '+v for i,v in t.items()),'game_text')
series(88,r'''20 Escolha uma mensagem.\c|Você escolheu a mensagem\n“@”\c|Treinadores favoritos|Sobre mim|Meus passatempos|Frases comuns|Sobre Pokémon|Vida em Alola|Metas de Treinador|Vamos conversar|Pensamentos felizes|Frustracao|Tristeza|Diversao|Surpresa|Saudacoes e despedidas|Em voz alta|Respostas comuns|Em acao|Tipo favorito|Meus desejos|Como me sinto
55 Escolha por mim!
57 Aqui você pode registrar as mensagens que quer\nenviar a outras pessoas.\n\nAs mensagens se dividem em categorias.\n\nEscolha uma categoria e depois uma mensagem.''')
t={}
nat={r['source']:r['target'] for r in read(bank_path('game_text',87))['records']}
for r in read(bank_path('game_text',103))['records'][1:26]:
    name=re.sub(r'\[VAR [^\]]+\]','',r['source'])[8:]
    t[r['id']]='Natureza: @'+nat[name]+'@'
met=r'Data do encontro: @/@/20@\nLocal: @@@\nNível no encontro: '
arr=r'Data de chegada: @/@/20@\nOrigem: @@@\nNível na chegada: '
egg=r'Ovo obtido: @/@/20@\nOrigem: @@@\nEclosao: '
for i in range(2):
    p='Aparentemente ' if i else ''
    t[26+i]=met+p+'@'
    t[28+i]=t[46+i]=arr+p+'@'
    t[30+i]=t[48+i]=egg+p+r'@/@/20@\nLocal: @@@'
    t[32+i]=t[30+i].replace('obtido','recebido')
    note=r'\nObs.: '+('Parece ter sido um encontro do destino.' if i else 'Um encontro do destino.')
    t[34+i]=t[26]+note
    t[36+i]=t[30]+note
for i,x in enumerate(['Adora comer','Tira muitas sonecas','Vive cochilando','Vive espalhando coisas','Gosta de relaxar','Tem orgulho da própria forca','Gosta de se debater','Se irrita com certa facilidade','Gosta de brigar','Tem pavio curto','Tem corpo robusto','Aguenta golpes','Persiste muito','Tem boa resistência','Tem perseveranca','Gosta de correr','Presta atencao aos sons','Age por impulso e faz bobagens','Faz uma graca de vez em quando','Foge depressa','Tem muita curiosidade','Adora fazer travessuras','Tem muita astúcia','Vive no mundo da lua','Tem muitas manias','Tem muita forca de vontade','Tem certa vaidade','Adora desafiar','Odeia perder','Tem certa teimosia']):
    t[50+i]='Característica: '+x
entries(103,'\n'.join(str(i)+' '+x for i,x in t.items()),'game_text')
