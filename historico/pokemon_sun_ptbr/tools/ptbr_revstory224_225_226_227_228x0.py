from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [224,225,226,227,228]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''224.3 máscara ai=>máscara aí
224.5 E a Lílian, @? Você perdeu a\nLílian de vista por aí?@
226.1 Ainda bem que encontrei você!/Para viajar por Ula’ula, nada melhor\nque montar em Mudsdale./Aceite sem receio. É meu jeito de agradecer\npelo que fez na Ilha Akala.@
228.0 Saudacoes, desafiante! Sinto muito, mas\nesta é uma barreira dos Capitaes./Só pode passar por aqui quem concluiu\na prova do tipo Fantasma.
228.1 Isso ai=>Isso aí
228.5 Meu Poliwhirl tem a Habilidade Absorcao de\nÁgua. Ele adora um banho de vez em quando.'''.strip().splitlines():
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
