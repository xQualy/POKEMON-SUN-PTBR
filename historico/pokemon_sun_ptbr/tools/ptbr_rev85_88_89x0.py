from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [85,88,89]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''85.45 Pois pode escrever o que eu digo!\nVou ganhar essa batalha aqui!
85.50 Meu taco pode parecer fora de lugar aqui,\nmas prometo que nao vou usá-lo como arma.
85.65 Eu queria tanto disputar uma Batalha Real\nque vim de longe até Alola só pra isso!
85.130 Se eu só trabalhar, vou acabar enlouquecendo.\nVai ser bom mudar um pouco de ares.
85.150 Finalmente chegou até mim! Vou te mostrar\ncomo batalha um Treinador de verdade!
85.180 Acredite se quiser, já fiz luta livre.\nParece que voltei aos meus tempos de glória!
85.250 Essa vai ser a melhor batalha da história!'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 dupl={(rs[k]['source'],rs[k]['target']):v for k,v in fix.items()}
 for r in rs:
  pair=r['source'],r['target']
  if pair in dupl:fix[r['id']]=dupl[pair]
 approve(n,fix,'Revisao contextual bilíngue de menus, mensagens e comandos de interface.',ids=range(0,10000))
