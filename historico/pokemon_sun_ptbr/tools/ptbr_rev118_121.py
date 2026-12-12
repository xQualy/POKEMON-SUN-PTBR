from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
for n in [118,121]:
 fix={}
 for r in read(bank_path('game_text',n))['records']:
  i=r['id']
  t=r['target'].replace('Ilha de ','Ilha ').replace(r'Ilha\nde ',r'Ilha\n')
  if n==121 and i in (40,46,52,58):
   island=['Melemele','Akala','Ula’ula','Poni'][(i-40)//6]
   t=fr'Zzt! Já sinto o sabor da vitória! Falta\ntao pouco pra completar a Pokédex de {island}!'
  fix[i]=t
 if n==121:
  fix[19]=r'Sabia que a evolucao de certos Pokémon depende\ndo lugar onde estao ou até da hora do dia, zzz?'
  fix[61]=r'Já tem quase 100 Pokémon na Dex, zzz!\nQuantos Pokémon diferentes, hein?\r\nUnzzz sao incríveis... como eu! Zz-zz-zz!'
  fix[179]=r'Zzzrk?! Espere... Iszzzo é...\nÉ um Pokémon Mítico?!'
 approve(n,fix,'Comparacao das avaliacoes e avisos da Pokédex, das falas de Rotom e da grafia das ilhas.')
