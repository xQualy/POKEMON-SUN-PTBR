from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [111,112,113,114,115]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''111.2 Isso ai=>Isso aí
111.4 Mas primeiro vá contar pra sua mae o que\nvocê anda fazendo./Depois, vá até a Marina na Cidade de\nHau’oli. Isso aí!@
111.10 Como já contei, uma vez, quando eu estava\nem perigo, Nebby salvou minha vida./Agora é minha vez de salvar Nebby!@
112.1 Opa, calma aí! Nada de chamar meu barco\nde velho! Ele nao é velho.../É um clássico. Já tem muita milha\nnáutica nas costas, viu?@
112.5 Isso ai=>Isso aí
114.0 Isso ai=>Isso aí
114.8 Já avisei que, vestido assim, você vai\nassustar quem ainda nao te conhece...@
115.1 Sou Mallow, uma das capitas daqui!=>Sou Mallow! Sou uma das Capitas daqui!
115.5 E, claro, há outros Capitaes além da\nMallow aqui na Ilha Akala.@
115.14 Ah, já sei aonde vou primeiro!\nDireto pro Centro Pokémon!@'''.strip().splitlines():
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
