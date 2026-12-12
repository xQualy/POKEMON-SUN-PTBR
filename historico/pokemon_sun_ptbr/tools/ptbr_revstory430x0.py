from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [430]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''430.1 Estava esperando por você... @.@
430.16 @, estas Poké Bolas sao para você.\nSao as Bolas Criatura~que vai usar nesta missao!@
430.23 Sim, claro! Eu e meus Pokémon ficamos bem!/Tivemos alguns momentos difíceis...\nAs Ultracriaturas nos cercaram e atacaram~pelos lados. Por pouco escapamos...@
430.29 Hehe... Você nao tem jeito, senhor Looker./Mas já adiamos isso por bastante tempo.\nVocê deve estar mesmo com fome./Desta vez, deixe comigo. Vou achar um\nrestaurante com uma comida deliciosa! ♪@
430.38 Esse bobo de coracao mole aqui teve pena\ndo monstro por um instante./Foi o bastante para a Ultracriatura matar\na terceira integrante da nossa equipe.@
430.54 Outro daqueles monstros apareceu.\nDesta vez, na Ilha Poni./Conto mais lá. A gente se vê no restaurante\nflutuante da Vila do Povo do Mar.@'''.strip().splitlines():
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
