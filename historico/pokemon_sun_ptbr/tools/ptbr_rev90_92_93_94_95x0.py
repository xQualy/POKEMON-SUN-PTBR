from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [90,92,93,94,95]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''90.13 Cancelar a selecao e voltar à tela anterior.
90.23 Boas-vindas ao PokéMercado!\nEm que posso ajudar?
90.57 Faltam Moedas Festival!
90.84 Volte sempre! Vou esperar por você.
90.86 Ah, @, é?\nE que quantidade deseja?
90.89 Aqui está seu incenso!\nAgradeco a preferência. Aproveite!
90.110 Você gosta de moda?\nQuer comprar artigos de moda?
90.131 Parece que seu desafio das ilhas continua\nmesmo depois de conquistar o título da Liga.
90.132 Nós, do PokéMercado, ficamos felizes\nem continuar apoiando sua aventura.
90.133 Boas-vindas ao Megamercado Thrifty, onde\nas ofertas sao de arrasar! O que deseja?
90.148 Que quantidade de @@\nvocê deseja?
94.11 Competicao Presencial
94.19 Inicializando os dados salvos...\nNao desligue o console.'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao contextual bilíngue de menus, mensagens e comandos de interface.',ids=range(0,1000))
