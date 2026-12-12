from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [263,264,265,266,267]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''263.12 De fato.../A vida lá fora nao foi nada gentil com você,\nhein? Veja como seu coracao endureceu./Se é Cosmog que você procura, talvez ele\nesteja lá embaixo.@
263.15 Estamos com pressa, Faba. Que tal nos\ndar uma carona de elevador?@
266.13 Null e eu... Temos mais em comum do que\nse imagina.~Nós dois somos o que fizeram de nós...@
266.15 as criaturas=>as Ultracriaturas
267.1 Esta pesquisa é a nossa vida! Se a puser em\nrisco, mando você pelos ares, crianca ou nao!
267.9 Relatório Aether: Ultrafendas/Além das Ultrafendas descobertas pelo\nprofessor Mohn, há outra dimensao./As variacoes de massa observadas ali sugerem\nque há formas de vida semelhantes a Pokémon./Por ora, chamamos esses seres de Ultracriaturas.'''.strip().splitlines():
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
