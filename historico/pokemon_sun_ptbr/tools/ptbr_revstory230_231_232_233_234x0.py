from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [230,231,232,233,234]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''230.0 capita=>Capita
231.0 Espera ai=>Espera aí
231.11 Ela ficou com a Hapu. As duas devem\nchegar logo.@
231.12 capita=>Capita
231.13 Já estou pegando carinho por esses\nmordedores de canela./Acho que vou ficar por aqui mais um pouco.\nÉ até relaxante, sabe?@
231.16 A Fun-da-sao Aether paga tudo!
232.2 raro ai=>raro aí
232.8 Mas ai=>Mas aí
233.3 E você, @!/Dá pra chegar ao local da minha prova\npela Vila Tapu./Vamos, venha comigo!@
234.2 é ai=>é aí
234.3 O Totem é travesso. Adora aprontar\ne brincar de esconde-esconde./Se fotografar os outros Pokémon do tipo\nFantasma daqui, ele vai sair pra brincar~e posar pra foto também!@'''.strip().splitlines():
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
