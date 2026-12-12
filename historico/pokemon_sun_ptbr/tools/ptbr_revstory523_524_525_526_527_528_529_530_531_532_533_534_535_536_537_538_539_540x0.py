from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [523,524,525,526,527,528,529,530,531,532,533,534,535,536,537,538,539,540]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''525.0 Tem se divertido? Dá pra ver um pouco\nde cansaco no seu rosto, mas alegria também./Descanse um pouquinho antes de sair\nde novo, meu bem.@
525.3 Ah! Esse amuleto é do desafio das ilhas?/Dê o seu melhor pra vencer o desafio!\nVou torcer por você até o fim!@
525.8 Enquanto você gostar de aventuras,\no desafio das ilhas nunca precisa acabar~pra você e seus Pokémon, né?@
535.1 Os Pokémon sao parceiros indispensáveis\nna minha pesquisa./E todo mundo mora aqui comigo.\nJá somos uma família!@
535.14 Paraiso=>Paraíso
535.20 “Hoje aconteceu tanta coisa! Nebby queria\nmuito ver as Ruínas do Conflito. Mas,\nquando fomos até lá, Spearow atacaram\nNebby! Foi terrível. Nao pude fazer nada\nalém de ficar olhando.”/“Mas alguém apareceu e nos ajudou.\nAchei que o pessoal da Aether tivesse\nnos encontrado. Mas era @um garotouma garota\nque o professor conhece.\n@... Nao vou me esquecer @deledela...”
535.23 Substituto usa 1/4 dos PS de um Pokémon\npra criar uma cópia dele. Legal, né?/O melhor é que protege seu Pokémon\nda maioria dos golpes de status./E dá pra fazer uma combinacao incrível\ncom itens ativados quando o Pokémon~perde ou recupera PS, entendeu?/Agora que venceu a Liga, capriche\nnas técnicas de batalha, hein!@
537.4 Que Pokémon será que vivem lá dentro...=>Que Pokémon vivem lá dentro, hein?'''.strip().splitlines():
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
