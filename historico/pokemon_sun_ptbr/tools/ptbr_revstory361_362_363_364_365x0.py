from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [361,362,363,364,365]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''361.3 Finalmente venci meu avo numa batalha\nem que ele deu tudo de si!/Agora só paro quando vencer o Campeao\nmais forte de Alola também!~É de você que estou falando, @!@
361.7 Os Pokémon escolhem os kahunas.\nO povo escolhe o Campeao./Fico feliz de ver o comeco de uma nova\nera em Alola.@
361.8 De que um Treinador Pokémon precisa\npara ter sucesso?/Cada um deve ter sua resposta. Eu...~Quero enfrentar o rival mais forte de todos.@
361.9 A gente aprende muito quando perde, sabe?\nEu aprendo, pelo menos...~Perder mostra como ficar mais forte./Fico feliz por termos batalhado. Tive a ajuda\ndo Campeao para ficar mais forte.@
361.23 Você é forte demais, @.../O “Chama-Pokémon Totem 2.0” funciona\nque é uma beleza! Agora acho que vou.../criar um programa para aprimorar\no próprio Sophocles!@
361.26 capitao=>Capitao
361.35 Falhei de novo... como sempre. Eu tinha\nprometido que dessa vez ia conseguir!~Que nunca mais ia falhar!/Posso sentir um pouco de inveja, né?\nDe que outro jeito vou ficar mais forte?/Minha equipe e eu derrotamos tantos\nPokémon para chegar aqui!@
363.0 rastro de Pokémon=>rastro do Pokémon
363.2 Você perdeu o Pokémon de vista, mas\nainda há sinais dele por perto...
364.28 2, e=>2 e
365.13 2, e=>2 e'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  v=v.replace('~',r'\r\n').replace('/',r'\c\n')
  if '=>' in v:
   a0,b0=v.split('=>',1)
   assert a0 in rs[i]['target'],(n,i)
   fix[i]=rs[i]['target'].replace(a0,b0)
   continue
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['target']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao bilíngue de diálogos e mensagens em contexto, incluindo sentido, voz e concordancia.',category='story_text',ids=range(0,10000))
