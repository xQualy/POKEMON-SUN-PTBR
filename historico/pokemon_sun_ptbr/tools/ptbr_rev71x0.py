from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [71]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''15 ... ... ...\c\nSua foto foi enviada! Já comecou\na chuva de comentáriozzz!
56 Que belo enquadramento!
82 Tá querendo me pegar de surpresa?
83 Uau! Você montou essa cena?
114 Essa tem um charme todo especial.
130 Tem estilo, mas ficou desfocada demais.
141 Você deve ser uma celebridade da fotografia!'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das falas de Rotom e dos comentários informais do Pokévisor.',ids=range(0,156))
