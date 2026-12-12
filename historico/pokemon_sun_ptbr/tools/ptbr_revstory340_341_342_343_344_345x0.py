from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [340,341,342,343,344,345]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''341.6 Oh ho ho! Fui o segundo a enfrentar você?/Uns dirao que já percorreu metade do\ncaminho. Outros, que ainda falta metade.~É você quem decide como encarar isso.@
342.1 A gente dispensa apresentacoes, né?\nChegou a hora de me enfrentar!@
342.2 Seu olhar mudou desde o dia em que nos\nconhecemos na Ilha Akala./Será que viveu algo que vai guardar\npara sempre no coracao?/Bem, é hora de seguir em frente.@
343.1 tapu=>Tapu
343.4 capita=>Capita
344.3 Entao veio batalhar comigo de novo!/Se eu vencer você, que está no topo de\nAlola, vou poder encarar o mundo!/Prepare-se, @!@
345.0 isso ai=>isso aí
345.3 Vamos fechar seu desafio das ilhas\ncom chave de ouro!/E celebrar o início de uma nova jornada\npra você e pra Liga Pokémon!~Vamos batalhar à altura deste momento!@'''.strip().splitlines():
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
