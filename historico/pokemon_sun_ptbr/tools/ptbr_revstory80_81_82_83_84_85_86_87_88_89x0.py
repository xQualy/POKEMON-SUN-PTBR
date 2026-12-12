from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [80,81,82,83,84,85,86,87,88,89]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''80.0 Vi aqueles cabecas-ocas da @Equipe Skull@\nrondando a Marina de novo.~Avisei o Capitao, é claro.
81.0 Ei, ei, ei, pode escutar!/Seja quando ou onde for, a Equipe Skull\nnao vai te cumprimentar!@
81.1 capitao=>Capitao
81.2 capitao=>Capitao
81.10 Se liga em como eu viro o jogo!\nCom Pokémon eu mando muito, mano!@
82.1 Confesso que me chamou a atencao desde\nque vi você na Escola de Treinadores.../O Professor Kukui levou você até lá e,\npelo que vi, você e seus Pokémon venceram~nossa professora com tanta facilidade!/Pois bem! Deixe-me ver se você já pode\nencarar minha prova!@
82.2 capitao=>Capitao
83.1 Nao entendo as ruas daqui...=>Nao sei andar por aqui...
84.0 E ai,=>E aí,
84.3 marina=>Marina
87.1 Agora é pra Figycar de olho!\nVou Anabocanhar essas Frutas!@
87.4 Pera ai=>Pera aí
87.5 Quer arrumar encrenca com a gente, mano?/Você e o Capitao venceram lá na Marina,\nmas se a gente jogar sério, já era!@
87.11 Sério isso?! Para de bancar o durao!/Que raiva, mano! Bora perturbar o Ilima\nde novo!@
89.0 E ai,=>E aí,'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  v=v.replace('~',r'\r\n').replace('/',r'\c\n')
  if '=>' in v:
   a0,b0=v.split('=>',1)
   assert a0 in rs[i]['target'],(n,i)
   fix[i]=rs[i]['target'].replace(a0,b0)
   continue
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['target']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao bilíngue de diálogos e mensagens em contexto, incluindo sentido, voz e concordancia.',category='story_text',ids=range(0,10000))
