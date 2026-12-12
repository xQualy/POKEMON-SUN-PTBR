from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [84]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''23 Agora, pro coracao da caverna! Chegou\na hora de pegar seu primeiro Cristal Z! Zzzt!
28 Já avisou sua mae que vai se aventurar\npor aí? Próxima parada, Marina, zzz!
40 Quer ver o charme de Ilima de novo? Ele\nte espera na entrada da caverna, zzz!
67 Meus circuitos acenderam! É eletrizante!\nBora curtir o Domo da Batalha Real, zzz!
69 A primeira danca foi diferente da segunda?!\nO que foi que eu nao vi, zzz?!
70 Passe pela barreira do Capitao e parta pra\npróxima aventura! Você tá pegando fogo! Zzzt!
72 Zzrt? Terceira prova na Ilha Akala?\nRumo à Selva Lush! Parece um luxo!
77 O quê? O professor acha que a gente nao tem\nmais o que fazer além de ler e bater papo?
100 Depois da barreira do Capitao, a gente\nfinalmente vai chegar à Rota 12!
119 Chamaram os laboratórios secretos de...\nLaboratórios Secretos A e B? Mau sinal, zzz...
122 Corra atrás de Hau! Vamos ficar pra trás!\nMexa esses pezoezzz humanos!
133 Continue batendo perna na Ilha Poni!\nTem muito pra explorar por aqui, zzz!
138 Zzt! Nao vamos comer poeira atrás de Hapu!\nJá pra Vila do Povo do Mar!
150 Tem uma prova no Grande Canion de Poni?\nZrrmm... O canion todo já nao é uma prova?
152 Mais uma prova vencida! Mas acho que a\nprova de verdade é seguir em frente, zzz!
172 Dizem que uns Treinadores de dar medo\nse reúnem na Ilha Poni... Zzt?'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Confronto das pistas de Rotom com o roteiro, destinos, termos de prova, trocadilhos e voz.',ids=range(0,182))
