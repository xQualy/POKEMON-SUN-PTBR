from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [39,40,41]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''39.87 Pesquise tons de vermelho!
39.88 Pesquise tons de verde!
39.89 Pesquise tons de laranja!
39.90 Pesquise tons de roxo!
39.91 Pesquise tons de amarelo!
39.92 Pesquise tons de azul!
39.93 Pesquise tons de azul-marinho!
39.94 Pesquise tons de rosa!
39.95 Teste de vantagens entre tipos!
39.97 Teste de vantagens invertidas!
39.143 Converse com quem nasceu depois de todos\nos irmaos!\n\nDicas:\n･ Nasci depois dos meus irmaos.\n･ Conheca bem as pessoas da sua lista VIP.
40.7 Troca por Conexao
40.10 Batalha por Conexao
40.64 Solicitando uma Troca por Conexao...
40.65 @ convida você para\numa Troca por Conexao.
40.73 A comunicacao sem fio está desativada.\nAtive-a para continuar.
41.7 Estabelecimentos instalados:'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao contextual bilíngue de menus, mensagens e comandos de interface.',ids=range(0,10000))
