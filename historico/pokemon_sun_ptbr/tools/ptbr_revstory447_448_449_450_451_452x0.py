from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [447,448,449,450,451,452]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''447.3 Um Soco da Sorte...\nSe Chansey segurar este item,~a chance de acerto crítico aumenta!/Você vai ter muita sorte!
450.6 título de campeao=>título da Liga
451.1 um Pokémon Dragao=>um Pokémon do tipo Dragao
452.0 Boas-vindas à loja Antiguidades das Eras.\nAqui só vendemos pecas selecionadas.
452.8 Boas-vindas à loja Antiguidades das Eras.\nAqui só vendemos pecas selecionadas./Recebemos novidades hoje, se quiser ver.\nO dono pode explicar melhor./É o cavalheiro ao meu lado.
452.38 consegui esse=>consegui essa placa
452.40 consegui esse=>consegui essa placa'''.strip().splitlines():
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
