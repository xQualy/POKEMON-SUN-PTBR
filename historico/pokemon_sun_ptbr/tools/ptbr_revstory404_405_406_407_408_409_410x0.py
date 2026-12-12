from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [404,405,406,407,408,409,410]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''404.21 Surfar e Cachoeira sao MTs superfortes!/Que tal ensinar esses golpes a um dos\nseus parceiros do tipo Água?
406.14 Xo!=>Xispa!
407.1 Aqui em Alola temos Bercários, mas só\ntomamos conta dos seus Pokémon./Eles nao ficam mais fortes nem aprendem\ngolpes, mas pesa menos no seu bolso!
409.15 Eu já devia voltar para o mar,\nmas aqui é tao bom.../Todo o povo do mar se apaixonou por Poni.\nAté o chefe entrou nessa, e eu também!
410.5 Sou o pai do Kiawe. Fico feliz por ele\nter feito amizade com você./Foi você que conquistou o primeiro\ntítulo da Liga de Alola, né?/E tao jovem! Que grande conquista!
410.6 Acho que você merece um presentinho\npara comemorar o título da Liga.
410.8 Meu filho ficou muito feliz quando soube\nque você venceu a Liga./Espero que essa amizade dure. Nem parece,\nmas ele sempre foi uma crianca solitária.'''.strip().splitlines():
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
 for i,r in enumerate(rs):
  if 0<=i<=9999 and r['status']=='translated':
   before=fix.get(i,r['target'])
   after=re.sub(r'(?<=\w\.\.\.)(?=[A-Za-zÀ-ü])',' ',before).replace('Pokébola','Poké Bola').replace('At. Esp.', 'Atq. Esp.')
   if before!=after:fix[i]=after
 approve(n,fix,'Revisao bilíngue de diálogos e mensagens em contexto, incluindo sentido, voz e concordancia.',category='story_text',ids=range(0,10000))
