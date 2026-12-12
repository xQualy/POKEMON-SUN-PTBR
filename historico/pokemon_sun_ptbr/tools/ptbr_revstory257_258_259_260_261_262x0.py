from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [257,258,259,260,261,262]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''257.5 Vamos sair pelo terminal de balsas./Você vem comigo, queira ou nao.\nSó quero saber de uma coisa...~Já pode ir ou nao?@
258.7 Se a Equipe Skull pelo menos limitasse\nsuas confusoes à Cidade de Po...~Pra que esse escarcéu todo, hein?@
259.0 Você ai=>Você aí
259.1 Você ai=>Você aí
259.7 mas nao que era tao bom assim.=>mas nao sabia que você mandava tao bem.
260.2 Nao vou... Se eu fosse mais forte,\na Lílian nao teria.../Vou fazer o que for preciso pra gente voltar\na sorrir e se divertir nessa aventura!@
261.6 Vamos perguntar por aí?
262.3 Já imaginava que isso podia acontecer.\nMas, mesmo assim.../Que droga.@'''.strip().splitlines():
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
 approve(n,fix,'Revisao bilíngue de diálogos e mensagens em contexto, incluindo sentido, voz e concordancia.',category='story_text',ids=range(0,10000))
