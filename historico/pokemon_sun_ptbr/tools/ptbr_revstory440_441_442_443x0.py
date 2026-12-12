from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [440,441,442,443]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''440.16 Parece que o Pyukumuku que você acabou\nde arremessar era o último da praia.
442.23 Machamp tem 5'03" de altura e pesa 286,6 lb./Ele corre com passos suaves e afasta\nos obstáculos sem dificuldade!/É a montaria perfeita para quem quer\nsentir o carinho dos Pokémon!
443.11 Esta é Grimey, minha querida Grimer!/Ela entende de comida. Adora comer!\nE sabe qual é o prato favorito dela? Lixo!/Somos parceiras neste trabalho.\nVamos, dê um oi bem carinhoso pra ela!
443.36 Muito bem. Muito bem mesmo!\nAgora dá até para comer neste chao!/Vou dar a você o título de Estrela da\nFaxina! E isto aqui para acompanhar.'''.strip().splitlines():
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
