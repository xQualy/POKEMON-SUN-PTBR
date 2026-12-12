from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [159,160,161,162,163]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''159.14 Há lendas sobre Pokémon temíveis que\nsurgiram da Ultrafenda. É por isso~que se acredita na existência~de uma dimensao misteriosa.@
159.16 É uma pista frágil, mas nao posso\nignorá-la./A própria Pokédex já traz muitos indícios\nde que existem outras dimensoes,~nao é mesmo?@
161.0 E ai=>E aí
161.1 E ai=>E aí
161.3 Boa sorte!/Olivia mora na Cidade de Konikoni,\ndepois do Túnel de Diglett!/Mas cuidado com a Equipe Skull!@
161.5 Túnel Diglett=>Túnel de Diglett
163.0 Ei, @!/Entao você passou pelas provas dos três\nCapitaes, né?/Vá falar com a kahuna Olivia! Ela mora\nna cidade depois do Túnel de Diglett.@
163.1 Túnel Diglett=>Túnel de Diglett'''.strip().splitlines():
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
