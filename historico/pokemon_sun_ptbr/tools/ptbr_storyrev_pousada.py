from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
from collections import defaultdict
import re
updates=defaultdict(dict)
for row in r'''424.24 Nós da fundacao temos culpa pelo\nsurgimento das Ultracriaturas...\c\nPor isso, farei tudo o que estiver\nao meu alcance para ajudar.\c\nPor ora, sugiro que volte a falar com\na senhorita Anabel na pousada de Akala.\c\nEla pode ter descoberto algo novo.@
426.78 Vou na frente para a Ilha Melemele\ne montarei uma nova base na pousada de lá.\c\nJunte-se a nós assim que puder,\n@.@
426.79 Vamos já para Melemele!\nContamos com você, @!\c\nLembre que a pousada de Melemele\nfica na Rota 2!@
428.70 Voltaremos à pousada que usamos antes\ncomo base de operacoes em Akala.\c\nEspero que se junte a nós assim que\npuder, @.@
428.71 De volta a Akala!\nAinda contamos com você, @.\c\nA pousada da Rota 8, em Akala!\nÉ para lá que você deve ir!@
429.54 Vou para a Ilha Ula’ula e prepararei\nnossa nova base na pousada de lá.\c\nJunte-se a nós assim que puder,\n@.@
429.55 Vou para Ula’ula...\nConfio que você também irá, @...\c\nA pousada da Ilha Ula’ula fica na Rota 13...@
432.38 E agora... acho que está na hora de ir.\c\nVou ficar na pousada da Ilha Melemele,\nentao passe lá quando quiser.@
518.0 É uma bela pousada, nao é?\c\nSempre damos o nosso melhor. Dá pra\nentender por que estamos sem vagas, né?'''.strip().splitlines():
 key,t=row.split(' ',1)
 n,i=map(int,key.split('.'))
 r=read(bank_path('story_text',n))['records'][i]
 vs=iter(re.findall(r'\[VAR [^\]]+\]',r['source']))
 t=re.sub('@',lambda m:next(vs),t)
 assert next(vs,None)==None,key
 updates[n][i]=t
for n,v in updates.items():approve(n,v,'Revisao contextual de sentido, voz, termos, linhas e concordancia em relacao ao inglês.','story_text',set(v))
