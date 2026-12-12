from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [639,640,641,642,643,644,645,646,647,648,649,650,651,652,653,654,655,656,657,658,659,660,661,662,663,664,665,666,667,668,669,670,671]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''639.1 Boas-vindas a bordo do Expresso Exeggutor!/Nosso histórico de seguranca é de matar!\nVamos, vamos! Pode subir!
640.0 bencao=>bêncao
658.0 Pokémon Inseto=>Pokémon do tipo Inseto
658.2 Pelo jeito, em vez de queimar lenha, esta\nlareira abrigava um Pokémon do tipo Fogo.
660.0 lencois=>lencóis
644.0 Ah! Você vive passando no Centro Pokémon,\nnao é?/Mesmo em ruínas, este lugar continua\nespetacular, nao acha?~Ainda que agora nao haja nada para ver./O curioso é que todo esse vazio me faz\nimaginar o que poderia haver aqui...~Algo maravilhoso...
644.1 Ah! Você vive passando no Centro Pokémon,\nnao é?/Mesmo em ruínas, este lugar continua\nespetacular, nao acha?~Deve haver algo para encontrar aqui.../Mas, mesmo que haja algo aqui agora,\ntalvez ainda falte acontecer algo~que já deveria ter acontecido...
648.0 Ah! Você vive passando no Centro Pokémon,\nnao é?/Mesmo em ruínas, este lugar continua\nespetacular, nao acha?~Ainda que agora nao haja nada para ver./O curioso é que todo esse vazio me faz\nimaginar o que poderia haver aqui...~Algo maravilhoso...
648.1 Ah! Você vive passando no Centro Pokémon,\nnao é?/Mesmo em ruínas, este lugar continua\nespetacular, nao acha?~Deve haver algo para encontrar aqui.../Mas, mesmo que haja algo aqui agora,\ntalvez ainda falte acontecer algo~que já deveria ter acontecido...'''.strip().splitlines():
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
