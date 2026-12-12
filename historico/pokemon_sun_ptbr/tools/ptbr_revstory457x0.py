from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [457]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''457.1 Entao venceu todos os Treinadores\nda Rota 3, nao foi?/Você abalou minha serenidade! Meu coracao\nera um lago tranquilo. Agora já nao é!
457.37 Parece que concluiu seu treino e venceu\nos outros Treinadores da Rota 12.../Entao eu, o kahuna da Rota 12, lhe darei\na honra de uma batalha!
457.47 Nao posso me contentar com o título\nde kahuna de uma área tao pequena.../Acho que chegou a hora de conquistar\no mundo!
457.70 Mas tome isto para ter ainda mais\nresistência e disposicao. ♪
457.75 Prepare-se para o extraordinário Poder Z\nque eu e meus Pokémon vamos mostrar!@
457.97 Já venceu todos os Treinadores da Rota 15?\nVocê nao perdeu tempo!/Se tem tanto talento assim, acho que\ntambém vou usar meu Poder Z.
457.105 Boa! Você passou na minha provinha.\nQue forca, hein?
457.107 Todo mundo que vejo encarando o desafio\ndas ilhas tem um sorriso tao bonito.../Brilha tanto quanto a lua no céu\nde Alola à noite./Nao ganho um centavo, mas, com tantos\nrostos felizes, como vou largar esse trabalho?'''.strip().splitlines():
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
