from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [164,165,166,167,168,169]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''164.8 Do outro lado fica a Cidade de Konikoni./É onde fica minha loja. Vejo você lá!@
165.0 Ufa.../Com Olivia no comando, enfim conseguimos\nacalmar um pouco aqueles Diglett.
165.4 Os Diglett costumam viver em redes de\ntúneis que levam anos para escavar./Estamos aqui para que voltem aos túneis\ne as pessoas possam passar por aqui~sem ter de enfrentar tantos Pokémon.
166.0 Ah, fala sério.../Foi só a coisa esquentar que os Diglett\nme cercaram e me deram uma surra!/Desde quando Diglett usa Surra Coletiva?!@
166.1 Que raiva! Agora quero descontar a surra\nem algum otário./Nao se irrite só porque foi você quem deu\na bobeira de aparecer aqui bem agora!@
166.5 para ai=>para aí
168.2 Isso aí! Vamos vender esse Pokémon pra\nficar ricos! E daí? A gente assume!/Querem de volta? Entao venham pegar!@
169.3 Mas tem gente que é tao boba que até\nfica uma graca, nao acha?/Entendeu agora? Você vive pegando no pé\ndos meus queridos irmaos e irmas,~e isso tá me tirando do sério!@
169.4 Humpf! Você é forte, tenho que admitir./Mas mexa de novo com alguém da Equipe\nSkull e vai ver como eu luto a sério!@'''.strip().splitlines():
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
