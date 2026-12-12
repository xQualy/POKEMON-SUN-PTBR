from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [43]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''7 ・Em uma Troca por Conexao...
54 Troca por Conexao
77 Batalhas por Conexao
85 Trocas por Conexao
97 Artigos de moda coletados
119 Estabelecimentos instalados
153 Nas listas de jogadores, veja quem já\nvisitou sua Praca Festival. Há três listas\ndisponíveis, a de visitantes, a lista VIP\ne a de bloqueio.
158 A lista de bloqueio tem espaco para até\n100 jogadores. Você pode bloquear alguém\nao receber um pedido de batalha ou de\ntroca dessa pessoa.
176 Quer fazer uma Troca por Conexao?'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao contextual bilíngue de menus, mensagens e comandos de interface.',ids=range(0,10000))
