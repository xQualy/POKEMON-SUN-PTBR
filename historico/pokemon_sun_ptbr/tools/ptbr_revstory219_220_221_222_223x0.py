from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [219,220,221,222,223]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''219.0 capitao=>Capitao
219.2 capitao=>Capitao
219.3 capitaes=>Capitaes
219.4 capitao=>Capitao
220.1 bobo=>otário
221.0 Espera ai=>Espera aí
221.4 Venham os dois! Eu pesquiso golpes\nPokémon, entao estou sempre pronto~pra batalha, pode crer!/Numa Batalha Real, uso Ataque Veloz e\nIncinerar uma ou duas vezes e já era!/Pra ser o melhor, tem que vencer o melhor!@
222.2 Hoje à noite tem luta das boas! No canto\nadversário, o Professor Pokémon Kukui!~E neste canto, o chefe da Equipe Skull,~o cara mais durao da área... Guzma!@
223.0 capitaes=>Capitaes
223.1 capitaes=>Capitaes
223.3 Fale por você, Guzma./Eu podia ter virado Capitao, mas escolhi\noutro caminho. Tinha outros sonhos, sabe?@
223.10 Esta pessoa é=>Apresento a você
223.17 Nao vai nada, sua peste!/Presta atencao, Kukui./Um dia vou destruir você. Mas antes vou\ndestruir tudo que você ama!@
223.18 Ha! Você nem sabe por que faz isso./Presta atencao, Kukui./Um dia vou destruir você. Mas antes vou\ndestruir tudo que você ama!@
223.19 Quer ver a destruicao em pessoa?\nOlha bem pra mim! É o Guzma, mano!@'''.strip().splitlines():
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
