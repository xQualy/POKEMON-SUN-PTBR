from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [426]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''6 Alguém... com interesse no assunto\nme mandou aqui... para entregar isto.@
14 É uma honra conhecer quem conquistou\no primeiro título da Liga de Alola./Perdoe a forma brusca como fizemos o convite./Meu nome é Anabel./Comando uma divisao secreta da Polícia\nInternacional, a Forca-Tarefa das UBs.@
19 Sim, UB-01... Symbiont. Acho que você\na conheceu como Nihilego./A Polícia Internacional usa codinomes\ncomo Symbiont para todas as UBs./Lembra do Pokémon com o qual aquela\nmulher, Samina, se fundiu?@
31 Enfim, chegamos ao ponto principal.\nVou falar sem rodeios.../Queremos a sua ajuda. Afinal, foi você\nque conquistou o título da Liga de Alola.@
39 É só uma formalidade, mas preciso saber\nse você dá conta deste trabalho./@, aceita batalhar comigo?/Vou esperar você se preparar. Faca o que\nprecisar e depois fale comigo.@
52 Aconteceu... alguma coisa, senhor Looker?\nSe falasse em português, eu entenderia./Por que tanta agitacao?@'''.strip().splitlines():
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
  if 0<=i<=76 and r['status']=='translated':
   before=fix.get(i,r['target'])
   after=re.sub(r'(?<=\w\.\.\.)(?=[A-Za-zÀ-ü])',' ',before).replace('Pokébola','Poké Bola').replace('At. Esp.', 'Atq. Esp.')
   if before!=after:fix[i]=after
 approve(n,fix,'Revisao bilíngue de diálogos e mensagens em contexto, incluindo sentido, voz e concordancia.',category='story_text',ids=range(0,77))
