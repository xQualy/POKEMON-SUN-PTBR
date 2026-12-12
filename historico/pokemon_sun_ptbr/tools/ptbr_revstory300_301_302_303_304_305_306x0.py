from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [300,301,302,303,304,305,306]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''300.4 Para ir à Ilha de Exeggutor, falem com\no chefe do povo do mar.~Espero que facam uma viagem segura!@
301.0 Conseguiram encontrá-la?
301.8 capita=>Capita
301.9 Combinado! A bordo do S.S. Magikarp,\na viagem até lá vai parecer um sonho!
303.2 Ufa... Era um Exeggutor, nao era?/Acho que, com o clima bom de Alola, ele\ncresceu um pouco mais do que eu gostaria!@
305.3 E entao... ela sorriu... e dancou comigo\nna chuva./Claro que nós duas ficamos resfriadas./Ela me deixou dormir com ela naquela cama\nenorme. Fiquei tao feliz que vivia acordando~minha mae só pra ver se nao era um sonho...@
305.5 Fazer alguma=>fazer alguma
306.6 Nao sei se assim vamos chamar o Pokémon\nLendário, mas podemos tentar!/Ao menos teremos tocado as flautas em\nhomenagem a ele, como se fazia antigamente./Obrigada por vir até aqui comigo, @!@'''.strip().splitlines():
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
