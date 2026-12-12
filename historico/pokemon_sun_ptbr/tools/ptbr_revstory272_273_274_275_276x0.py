from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [272,273,274,275,276]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''272.4 É coisa demais pra minha cabeca agora!/@! Vamos dar uns cascudos\nnesses cabecas-ocas!@
273.1 Passei tantos dias lutando sem ninguém\nao meu lado... Foi tudo em vao? É isso?@
273.3 Fiz um favor pro mimadinho e dei uma surra\nnele. É, fui eu mesmo./Sabe, até que eu gostava de você, garoto.\nSaiu de casa pra ficar cada vez mais forte./Isso é que era ter coragem./Chegou a entrar pra Equipe Skull.\nE ainda rejeitou a própria mae?!~Essa me impressionou.@
274.0 Ah, @. Faz tempo que nao nos\nvemos...@
274.14 Talvez eu tivesse escutado você se tivesse\nsido uma filha de verdade para mim.../Que pena.@
274.15 @... Fiquei tao feliz por você ter\nvindo me buscar.../Mas... vou ter que ser egoísta de novo...\nPreciso pedir mais uma vez... Por favor...@'''.strip().splitlines():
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
