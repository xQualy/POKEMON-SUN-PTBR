from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [428]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''4 Um sujeito misterioso que diz saber algo\nsobre a Ultracriatura./Ele insistiu que só daria mais detalhes\nse nos encontrássemos pessoalmente.../Mas, se ele tiver alguma informacao útil,\nnao podemos perder essa oportunidade.@
60 Ah, que curioso. Nesta ilha também?\nComo conhece tao bem os restaurantes daqui?@
61 ... .../F-foi por acaso! Quais eram as chances?\nEu disse chances, nao Chansey!/N-nao ligue para isso! O importante é\nque o lugar é muito popular!~Vou agora mesmo fazer uma reserva!@'''.strip().splitlines():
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
  if 0<=i<=69 and r['status']=='translated':
   before=fix.get(i,r['target'])
   after=re.sub(r'(?<=\w\.\.\.)(?=[A-Za-zÀ-ü])',' ',before).replace('Pokébola','Poké Bola').replace('At. Esp.', 'Atq. Esp.')
   if before!=after:fix[i]=after
 approve(n,fix,'Revisao bilíngue de diálogos e mensagens em contexto, incluindo sentido, voz e concordancia.',category='story_text',ids=range(0,70))
