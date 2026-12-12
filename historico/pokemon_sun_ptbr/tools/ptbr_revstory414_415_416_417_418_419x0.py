from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [414,415,416,417,418,419]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''414.4 Prontinho!/Essa sessao de lomi lomi rendeu!\nA amizade de vocês deve ter aumentado muito.
414.5 Prontinho!/Acho que essa sessao de lomi lomi\nfortaleceu a amizade de vocês.
414.15 ainda tem=>ainda têm
414.19 Quer saber de um Ovo? Deve estar com\npressa de conhecer quem está aí dentro!
415.4 ciencia=>ciência
415.5 ciencia=>ciência
416.6 Saiu @@!
417.3 montaria=>Montaria
417.31 montaria=>Montaria
417.32 montaria=>Montaria
418.5 ...Ha?=>...Ué?
419.5 Humm... o quê?'''.strip().splitlines():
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
