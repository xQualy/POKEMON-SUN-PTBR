from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [467,468,469,470,471,472,473,474,475,476,477,478,479,480,481,482,483,484]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''470.0 Meu nome é Sr. Hiper!/Quer saber por que sou tao hiperanimado?/Porque ajudo Pokémon com o Hipertreinamento!/Deixe-me explicar!/O Hipertreinamento ajuda Pokémon de\nNv. 100 a ficarem ainda mais fortes!/Esse treino especial pode aumentar a forca,\nos PS e outros atributos deles!/Se quiser que eu treine seus Pokémon,\ntraga Tampinhas. Eu coleciono!/Uma Tampinha comum dá direito a treinar\num único atributo./Com uma rara Tampinha Dourada, levo todos\nos atributos ao máximo de uma vez!
474.7 Vamos provar um sabor único, o da Malasada\nAmarga! Vamos comer agora mesmo! ♪/*nhac nhac* Hummm! É... é tao...!/Que amarga! Desculpem a cara feia, mas\nparece que lambi um Togedemaru!/Divida uma com um dos seus Pokémon\nque adoram sabores amargos! ♪
475.4 fofinhos=>molinhos
475.15 Golpes do tipo Terrestre nao alcancam\nPokémon do tipo Voador, certo?~Por isso, nao causam dano a eles.../Já os golpes do tipo Água sao supereficazes\ncontra Pokémon do tipo Terrestre!
476.18 Bufe=>Bufê
478.1 Todos os meus Pokémon sao do tipo Planta./Quero um Pokémon do tipo Água na equipe\npara vencer também os do tipo Fogo.'''.strip().splitlines():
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
