from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [379,380]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''379.30 Meu sonho é viver da danca do fogo./Faz tempo que estou juntando dinheiro\npara estudar danca no exterior./Mas acabei de perder meu emprego de meio\nperíodo. Parece que nada dá certo...@
380.1 Só restou isso da base da Equipe Skull! ♪\nJuntou a grana? Partiu, valeu! ♪@
380.2 A Equipe Skull ainda tá na pista! ♪\nA gente perdeu, mas ninguém desista! ♪/Parece que caímos num poco sem fim... ♪\nPor que veio num lugar assim? ♪/Essa roupa aí tá de amargar. ♪\nNa real, só dá pra gargalhar! ♪/Ei, olha o Spinda rodar! ♪@
380.6 Nunca viu regata de tanto respeito! ♪/Com a Regata Skull, o medo bate no peito! ♪@'''.strip().splitlines():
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
