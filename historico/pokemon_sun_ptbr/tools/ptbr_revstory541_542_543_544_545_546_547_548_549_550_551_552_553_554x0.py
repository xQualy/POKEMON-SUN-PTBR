from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [541,542,543,544,545,546,547,548,549,550,551,552,553,554]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''542.1 ... ... ... ... ... .../A cama é firme na medida certa. Os lencóis\nbranquinhos passam uma sensacao de limpeza\ne conforto.
544.0 Antes da prova, vale a pena se preparar\numa última vez em Paniola!/Mas onde se preparar para cruzar a Rota 4\ne chegar até a Vila Paniola?
544.1 Espere aí... Como chego à Vila Paniola\nmesmo? É pela Rota 4? Ou... hum...
544.2 Tome, meu bem. Um docinho pra você!\nPode dar ao seu Pokémon.
544.3 nivel=>nível
544.5 tres=>três
544.6 Dizem que as dancas tradicionais de Alola\nsao uma forma de agradecer./Talvez as poses do Poder Z também sirvam\npara expressar algum sentimento.
544.7 Alola!/Nao é engracado? Alola é o nome da regiao\ne também o jeito de dizer oi!
544.8 O que é isso? Você tem um Rotom Dex!/Entao deve estar se divertindo muito\nna Praca Festival, né?/Se ainda nao conhece, use o Botao X\npara abrir o menu X e toque na opcao~Praca Festival!
544.10 olharmos=>acharmos
544.18 Edifício Burnet
544.20 Há outro hotel na Ilha Akala, @Sr.Sra./Deixo a seu gosto refinado decidir\nqual dos dois oferece mais encantos./Eu prefiro o Hotel Tide Song. Fiz uma\nentrevista no outro e nao consegui a vaga.
544.22 ha muito=>há muito
544.23 Meu trabalho é levar os Pokémon dos\nhóspedes para passear e se exercitar, @Sr.Sra.
544.25 Como fa de túneis, quero comparar\na Caverna de Diglett, em Kanto,~com o Túnel de Diglett, em Alola!/E o Túnel de Diglett fica logo depois\ndaquela placa!
545.2 Fosseis=>Fósseis
546.0 Quer sentir como é fazer parte da realeza?\nÉ só participar da Batalha Real~no Domo da Batalha Real!
546.7 Os Oricorio ficam tao fofos quando bicam\nas flores para beber o néctar!/Já em batalha, o golpe Bicada Voraz\npermite que seu Pokémon coma a Fruta~que o alvo estiver segurando.
546.19 E fiz=>Eu fiz'''.strip().splitlines():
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
 for i,r in enumerate(rs):
  if 0<=i<=9999 and r['status']=='translated':
   before=fix.get(i,r['target'])
   after=re.sub(r'(?<=\w\.\.\.)(?=[A-Za-zÀ-ü])',' ',before).replace('Pokébola','Poké Bola').replace('At. Esp.', 'Atq. Esp.')
   if before!=after:fix[i]=after
 approve(n,fix,'Revisao bilíngue de diálogos e mensagens em contexto, incluindo sentido, voz e concordancia.',category='story_text',ids=range(0,10000))
