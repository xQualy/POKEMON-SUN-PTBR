from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [335,336,337,338]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''335.8 Poucos chegam à prova final, mas todo ano\nalguns jovens conseguem./Nessa, nada de pegar leve. Sao batalhas\nde verdade. Tem que dar tudo de si.@
336.2 E por que jornada passou.=>E como foi a sua jornada.
337.2 Ai Gladio=>Aí Gladio
337.5 @! Vamos decidir qual de nós~vai chegar primeiro à Liga Pokémon!/Minha equipe e eu estamos jogando pra\nvaler! Se quiser vencer a gente,~é melhor dar tudo de si!@
337.7 Entao é bom você virar Campeao./Vou treinar pra que, da próxima vez, eu\nderrote o Campeao da Liga, @!~Boa sorte, parceiro! Toma aqui!@
337.8 Que bom que foi você que se mudou pra\nAlola, @!@
338.0 E ai=>E aí
338.5 Que nada! Minha alma arde mais que uma\nQueimadura Explosiva!@
338.13 Os Líderes de Ginásio de Kanto deram uma\nsurra em mim e na minha equipe!/Mas vi meus Pokémon lutarem por mim até\no fim, colocando toda a alma nos golpes.@'''.strip().splitlines():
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
