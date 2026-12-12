from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [248,249,250,251]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''248.1 Esquenta nao! Temos um Barbaracle.../Quer dizer, uma barricada!/Vai se dar ao trabalho de tirar isso daí\nsó pra enfrentar uma crianca?@
249.2 Muito bem! Pelo visto você nao tem nada\ncontra seguir nossas tradicoes sagradas!
250.3 Alou! Aqui todo mundo se chama Recruta!\nDe que adianta escrever o nome?!@
251.7 Você só pode estar com defeito!@
251.8 Sabe o que eu faco quando uma máquina\ndá defeito?/Primeiro dou uma bela pancada nela!@
251.15 Um dia ainda vou te dar uma surra!\nNem que eu tenha que pedir ajuda a quem for!@'''.strip().splitlines():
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
