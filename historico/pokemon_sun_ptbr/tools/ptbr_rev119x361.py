from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [119]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''429 Surge do nada, murmura encantamentos,\nlanca maldicoes e provoca visoes\naterrorizantes nas pessoas.
440 Carrega uma pedra branca e redonda na\nbolsa da barriga. De vez em quando, dá a\npedra de presente a alguém de quem gosta.
445 Voa tao rápido quanto um aviao a jato.\nMergulha em bandos de Pokémon pássaros\ne engole o bando inteiro de uma só vez.
462 Três unidades geram magnetismo. Muita\ngente já confundiu Magnezone com um\nOVNI ao vê-lo voar pelo céu noturno.
507 Seu pelo preto e denso cresce sem parar.\nCuidar dessa pelagem rígida custa caro,\no que dificulta treinar este Pokémon.'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das descricoes da Pokédex em relacao ao original, incluindo habitat, comportamento, formas e medidas.',ids=range(361,541))
