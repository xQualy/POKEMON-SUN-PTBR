from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [614,615,616,617,618,619,620,621,622,623,624,625,626,627,628,629,630,631,632,633,634,635,636,637,638]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''614.5 Hihihi... Hihihihi...\nTenho amor máximo por minerais!~Sao a nata dos materiais!
617.11 A esquerda fica a Rota 10.=>Vire à esquerda para pegar a Rota 10.
620.4 guia de prova=>Guia de Prova
623.2 Que honra receber quem detém\no título da Liga Pokémon!
624.3 Sabia que uma vez eu vi um Pikachu\nque conhecia o golpe Surfar?/Se eu surfasse metade do que aquele\nPikachu surfa, já estaria feliz!
638.4 É um mapa do Jardim de Malie.\nSerá que o desenho forma alguma figura?'''.strip().splitlines():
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
