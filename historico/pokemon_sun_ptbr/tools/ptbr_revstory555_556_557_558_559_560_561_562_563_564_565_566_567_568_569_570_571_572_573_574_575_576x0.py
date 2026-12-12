from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [555,556,557,558,559,560,561,562,563,564,565,566,567,568,569,570,571,572,573,574,575,576]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''572.6 Os terminais de balsas de Alola podem\nparecer simples, mas sao ótimos!/É aqui que os passageiros embarcam.\nE é aqui mesmo que a gente faz~a manutencao das balsas!
572.7 por conexao=>por Conexao
573.0 Hotel Canto da Maré=>Hotel Tide Song
573.5 Hotel Canto da Maré=>Hotel Tide Song
573.12 uma Rotom Dex=>um Rotom Dex
574.5 posto de turismo=>Posto de Turismo'''.strip().splitlines():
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
