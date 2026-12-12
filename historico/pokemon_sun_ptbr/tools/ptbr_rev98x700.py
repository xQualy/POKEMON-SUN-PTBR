from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [98]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''713 Bater um recorde lutando pra valer?\nTalvez impressione a pessoa de quem gosto...
741 Tem hora que é preciso jogar sujo.\nSem resultado, nada disso adianta.
772 Nao consigo ir mais longe...\nAcho que é o fim pra mim também.
782 Se eu transformar a frustracao em treino,\ncom certeza vou ficar mais forte.
785 Em vez de apostar numa chance remota,\npreciso reconhecer meus limites.
831 Pra mim, quem se diz “velho, mas saudável”\nestá dizendo que é um ciborgue.
856 Quanto mais hóspedes mal-educados,\nmenos à vontade a gente fica.
891 E aí? Pokémon incríveis, né?\nQue tal comprar um?
894 Nao vendo um sequer...\nO que será que eles têm de errado...?
896 Q-Que foi? Eu ganho de vez em quando!
903 M-Muito bem! Que tal nós dois\nsoltarmos a energia de uma vez?
935 Agradeco a preferência! ...Até na folga\nme aparece aquele freguês de sempre...
955 Mostre a verdadeira forca de quem\nconquistou o primeiro título de Alola!
974 ...Mas nao pense que vai ganhar da gente\npra sempre.
994 É, a gente é bom mesmo é em acabar\num com o outro!
995 Vou mostrar a famosa danca dos meus Pokémon!
1020 Vamos batalhar! Quero enfrentar quem\nganhou o primeiro título da Liga de Alola!'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao das falas de Treinadores em sequência, com foco em voz, humor, sentido e resultado de batalha.',ids=range(700,1051))
