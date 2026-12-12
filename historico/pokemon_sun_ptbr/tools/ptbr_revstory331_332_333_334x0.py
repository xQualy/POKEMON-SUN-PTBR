from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [331,332,333,334]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''333.4 Você ai=>Você aí
333.20 Porque sinto o mesmo!/Conhecemos tanta gente na nossa viagem\npelas ilhas de Alola.../O professor Kukui e a professora Burnet.../O kahuna Hala e seu neto Hau.../E, claro, quem apareceu para salvar você\ncom tanta coragem no ataque dos Spearow...~@, que está aqui ao nosso lado./E tantas outras pessoas também...@
333.24 Mas nao comigo.../Nao sou Treinadora, Nebby. Nao posso viver\ncom você as aventuras que tanto deseja.~Nem oferecer as batalhas que tanto quer.@
333.25 @.../Quero que enfrente Nebby como só você sabe.\nDê a ele uma Poké Bola para chamar de lar.@
333.31 Com você, @... sei que meu Nebby\nvai ser bem criado.~Cuide bem dele!@
333.35 E... nada de sair correndo para outro mundo\nsem avisar ninguém!~Vai preocupar @!@'''.strip().splitlines():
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
