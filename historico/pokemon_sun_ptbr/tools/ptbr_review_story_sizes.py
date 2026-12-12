from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
from collections import defaultdict
updates=defaultdict(dict)
def edit(n,i,*pairs):
 t=read(bank_path('story_text',n))['records'][i]['target']
 for a,z in pairs:
  assert a in t,(n,i)
  t=t.replace(a,z)
 updates[n][i]=t
edit(5,72,('Dá pra se conectar a outros Treinadores a qualquer hora!','Conecte-se a Treinadores quando quiser!'))
edit(64,7,('Os cafés também podem oferecer mais que bebidas.','Nos cafés, há mais do que bebidas.'),('e que os funcionários às vezes dao dicas para as provas.','e às vezes dao dicas pra quem faz as provas.'))
edit(184,5,(r'Que bom que existem pessoas como vocês,\nque viajam pelas ilhas para aprender sobre Pokémon...',r'Que bom ver gente como vocês viajando\npelas ilhas pra saber mais sobre Pokémon...'))
edit(223,9,('Entao você é ','Você é '),(' do desafio das ilhas?',' do desafio das ilhas?'))
edit(223,23,('Agora a Equipe Skull vai ter que lamber as feridas!','A Equipe Skull vai ter que lamber as feridas!'),('Perdeu para ','Perdeu pra '),('que só estava fazendo as provas!','só fazendo as provas!'))
edit(263,21,('Cara, eu to... sem saber o que pensar de tanta coisa...','Cara... É tanta coisa que fiquei sem fala...'))
edit(288,9,('Desculpem por envolver vocês nos nossos problemas de família.','Perdao por meter vocês nessa briga de família.'))
edit(333,30,(r'Talvez eu nao tenha feito nada por você,\nNebby... mas fico feliz por ter te levado naquele dia.',r'Talvez eu nao tenha te ajudado, Nebby...\nMas fico feliz por ter te levado naquele dia.'))
updates[352][15]='Vamos, mostre '+make_branch('NUMBRNCH',253,'o parceiro','os parceiros')+r' que\n'+make_branch('NUMBRNCH',253,'esteve','estiveram')+r' com você em tantas descobertas,\r\nnovas experiências e aventuras\r\nno desafio das ilhas![VAR 0114(0005)]'
edit(370,10,('Sei que estou um dia adiantada, mas feliz aniversário!','É um dia antes, mas... Feliz aniversário!'))
edit(371,49,('Este Ovo parece pronto para eclodir a qualquer hora!','Este Ovo parece prestes a chocar!'))
edit(371,59,('Agora há mais chance de aparecerem Pokémon selvagens!','Agora é mais fácil ver Pokémon selvagens!'))
edit(371,183,('Sacuda o pé','Sacuda o pé de feijao'),('Dá para colher Pokéfeijoes uma vez por dia, mais ou menos.','A colheita é mais ou menos uma vez por dia.'))
edit(371,216,('Obrigado pela ajuda no desenvolvimento do Poké Pelago!','Obrigado por ajudar o Poké Pelago a crescer!'))
updates[413][29]=r'Depois disso, acho que vou conseguir...\nme despedir.'
updates[427][14]=r'Humm...\c\nBem, já recebi [VAR NUM1(0001)] de volta...\c\nMas onde '+make_branch('NUMBRNCH',2,'se esconde o último','se escondem os outros')+r'?\n'+('')+r'Ainda resta'+''+r' achar [VAR NUM1(0002)]!'
updates[658][1]=r'Dizem que o chefe Guzma é tao forte que nem\nganhou Pulseira Z, pra dar chance aos outros.'
edit(682,0,('Lugares aonde nao chego e pessoas que nao consigo proteger.',r'Lugares aonde nao chego e gente que nao\nconsigo proteger.'),(r'Por isso quero que todas as criancas da Casa Aether\nse tornem Treinadores superfortes!',r'Por isso quero transformar as criancas da\nCasa Aether em Treinadores superfortes!'))
updates[690][0]=r'Para detectar astros, usamos ondas como\nos raios infravermelhos e as ondas de rádio.'
for n,v in updates.items():approve(n,v,'Texto e contexto comparados à fonte. Ajustes de extensao, linguagem e variáveis.','story_text',set(v))
