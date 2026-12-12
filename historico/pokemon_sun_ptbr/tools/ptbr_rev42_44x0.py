from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [42,44]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''42.24 Quero ter uma mente brilhante.
42.30 Gosto dos garotos da classe Estrela em Ascensao!
42.61 Gosto das garotas da classe Estrela em Ascensao!
42.85 Ora, você...!
42.104 O QUE?! Nao pode ser!
42.117 Isso me emocionou demais!
42.133 Você tem olho vivo!
42.153 Meu codinome? Looker.
42.209 Vivo me descuidando.
42.219 Tenho raciocínio rápido.
42.255 Tenho vergonha fácil.
42.256 Me dedico bastante.
42.258 Tenho medo de tudo.
42.264 Vou levar meus Pokémon pro Hipertreinamento!
42.282 Mas que coisa!
42.374 Nasci depois dos meus irmaos.
42.445 Procuro alguém pra fazer dupla!
42.452 Que mentira...
42.521 Desmaiei!
44.90 Na boa'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 dupl={(rs[k]['source'],rs[k]['target']):v for k,v in fix.items()}
 for r in rs:
  pair=r['source'],r['target']
  if pair in dupl:fix[r['id']]=dupl[pair]
 approve(n,fix,'Comparacao das falas de perfil e das variantes repetidas da Praca Festival com perguntas e dicas das missoes.',ids=range(0,10000))
