from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [296,297,298,299]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''296.4 Para isso, vamos precisar da forca\nextraordinária de Machamp./Li sobre isso em um livro. Se bem me\nlembro, dizia.../“Ao montar em Machamp, use o @Empurrao@\nde Machamp. Pare diante de uma pedra~e aperte [U+E001]!”/Se a gente perder a paciencia, talvez\nseja bom sair um pouco e voltar~para ver tudo com outros olhos.@
296.5 uma criatura=>uma Ultracriatura
297.1 Os livros dizem que elas sao... digamos,\nimprevisíveis./Um encontro com elas nem sempre termina\ncomo a gente espera./Talvez seja por isso que.../mesmo depois de vir até estas ruínas,\nNebby ainda nao reagiu...@
299.1 tapu=>Tapu
299.3 tapu=>Tapu
299.10 O mundo das Ultracriaturas, hein.../Entao foi isso que veio à Ilha Poni?\nUma Ultracriatura?/Tapu Fini e eu tentamos enfrentá-la. Quase\nacabou com nós dois! Nao tínhamos chance.@'''.strip().splitlines():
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
