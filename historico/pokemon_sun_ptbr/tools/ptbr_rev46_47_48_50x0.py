from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [46,47,48,50]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''48.9 Nao há chapéus disponíveis.
48.10 Nao há acessórios de cabelo disponíveis.
48.11 Nao há óculos disponíveis.
48.12 Nao há blusas disponíveis.
48.13 Nao há pecas de baixo disponíveis.
48.14 Nao há meias disponíveis.
48.15 Nao há calcados disponíveis.
48.16 Nao há bolsas disponíveis.
48.23 Nao é possível escolher esse item agora.
48.24 Fica $@.\c\nVocê nao pode usar esse acessório com\nseu estilo atual. Quer comprar mesmo assim?
48.33 Obrigado pela confianca!\c\n*chuá chuá chuá*\n*chuaaa chuaaa*\c\n*flaap flaap flaap*\c\n*vrrrrmmmmmmmm*\c\n... ... ...\c\nAqui está! Tudo pronto.\c
50.5 Chapéus
50.7 Acessórios de cabelo
50.24 Regata universitária
50.79 Sandálias de tiras
50.81 Sapatilhas aquáticas
50.83 Sandálias de salto baixo
50.93 Mochila de náilon
50.94 Bolsa de ombro de náilon
50.111 Blusa frente única
50.112 Blusa frente única listrada'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao contextual bilíngue de menus, mensagens e comandos de interface.',ids=range(0,10000))
