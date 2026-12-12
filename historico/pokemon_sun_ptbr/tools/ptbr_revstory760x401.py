from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [760]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''498 Meu total de Batalhas por Conexao é @.
499 Meu total de Batalhas por Conexao é @.
540 Em um dia, meus Pokémon ganharam\num total de @ de Exp.!
541 Em um dia, meus Pokémon ganharam\num total de @ de Exp.!'''.strip().splitlines():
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
  if 401<=i<=560 and r['status']=='translated':
   before=fix.get(i,r['target'])
   after=re.sub(r'(?<=\w\.\.\.)(?=[A-Za-zÀ-ü])',' ',before).replace('Pokébola','Poké Bola').replace('At. Esp.', 'Atq. Esp.').replace('premio','prêmio').replace('tres níveis','três níveis').replace('voce ', 'você ').replace('por conexao','por Conexao').replace('SuperBatalha','Superbatalha')
   if before!=after:fix[i]=after
 approve(n,fix,'Revisao bilíngue de diálogos e mensagens em contexto, incluindo sentido, voz e concordancia.',category='story_text',ids=range(401,561))
