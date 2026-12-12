from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [502,503,504,505,506,507,508,509,510,511,512,513,514,515,516,517,518,519,520,521,522]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''502.0 recuar=>hesitar
505.2 Quando você erra uma captura, quem\nacha que recolhe as Poké Bolas que joga?
505.5 Está escrito na lousa como os tipos\nse saem uns contra os outros./Planta perde para Fogo.\nÁgua perde para Planta.~Fogo perde para Água./Há muitos outros tipos, cada um com\nsuas fraquezas, assim como esses três.
506.5 Ilha de Akala=>Ilha Akala
510.4 montaria=>Montaria
512.0 Será que existe uma Bolsa bonita\nem que caiba meu Pokémon?
517.1 montaria=>Montaria'''.strip().splitlines():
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
