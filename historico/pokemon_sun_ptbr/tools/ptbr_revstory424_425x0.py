from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [424,425]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''424.12 Ora, que piada, @! Já capturamos\ntodas as Ultracriaturas, nao é?/Aquele ser negro que vi refratando luz\nem Melemele só pode ter sido imaginacao!@
424.13 As Bolas Criatura sao Poké Bolas valiosas!/A senhora Lara, dos laboratórios secretos,\ndisse que uma única bola custa milhoes!/Parece que você ainda tem algumas.\nTenha muito cuidado ao usá-las!@
424.18 Entendido, jovem. Tome cuidado\npelo caminho!@
424.44 aumentam claramente de poder=>aumentam muito
425.4 Será que a Mimi lava a roupa dela?/Nunca vi ela trocar de roupa...'''.strip().splitlines():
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
