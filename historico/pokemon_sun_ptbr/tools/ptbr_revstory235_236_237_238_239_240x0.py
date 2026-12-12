from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [235,236,237,238,239,240]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''235.11 Você nem tocou na porta, mas ouviu um\nclique e ela se destrancou!
235.18 Ai tire=>Aí tire
236.0 Você sente que dois olhos te observam.../O Pokévisor ligou sozinho!
236.3 Uma foto foi adicionada ao seu Pokévisor!/Dá para ver Mimikyu na foto,\nmas a imagem está fora de foco!
240.1 Esse lugar já foi muito importante para\no povo daqui. Mas alguns só pensavam~em dinheiro e construíram uma loja.../Tapu Bulu faz muita coisa crescer, mas\nnao era isso que ele queria ver crescer!@
240.2 Vamos... É hora de voltar à Casa Aether!~@ deve estar esperando a gente!@'''.strip().splitlines():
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
