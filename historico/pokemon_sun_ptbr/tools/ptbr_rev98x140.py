from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [98]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''140 Deu cinco horas? Hora de batalhar!\nÉ a regra de ouro da mulher esperta!
145 Uma batalha dessas é só uma pausa...
165 Hein? Tá achando que eu sou do mal?\nQue nada, é só o visual.
172 Se o rosto e o visual sao sem graca,\no jeito é ter outros encantos.
177 Os Pokémon dos outros sao irresistíveis...
197 Ih... Uma bola rasteira...\nQuase nunca rebato assim...
260 Viemos até aqui passar a lua de mel,\nmas minha esposa sumiu por aí...
263 Minha esposa sumiu por aí.\nVocê precisa me ajudar!
264 A batalha acabou, mas onde foi parar\nminha esposa...?
265 Fiz tantas compras que fiquei sem um tostao...'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das falas de Treinadores em sequência, com foco em voz, humor, sentido e resultado de batalha.',ids=range(140,290))
