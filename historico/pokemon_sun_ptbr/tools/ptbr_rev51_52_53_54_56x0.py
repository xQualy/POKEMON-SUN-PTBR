from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [51,52,53,54,56]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''51.0 \nPreparando o carregamento do jogo\ne criando dados adicionais.\n\nNao retire o Cartao SD nem desligue\no console.
53.24 O Pokémon Global Link deixou de aceitar\nconexoes deste programa.\nhttp://www.pokemon-gl.com\n(Código de erro: 090-0211)
53.37 O Pokémon Global Link deixou de aceitar\nconexoes de Pokémon Sun e Pokémon Moon.\n(Código de erro: 090-0211)
56.10 Você errou o código ou a senha. Por um\ntempo, nao será possível digitar o código\r\nde novo.\c\nTente novamente mais tarde.\c
56.37 Sobre o que deseja saber mais?
56.41 A comunicacao sem fio está desativada.\nAtive-a para continuar.\c
56.50 Este código já foi usado.\c\nUm código usado uma vez nao pode ser\nreutilizado, nem mesmo em outro jogo.\c
56.77 Sobre o que deseja saber mais?'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao contextual bilíngue de menus, mensagens e comandos de interface.',ids=range(0,10000))
