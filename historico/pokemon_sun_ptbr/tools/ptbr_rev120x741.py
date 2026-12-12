from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [120]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''743 Algumas bolinhas de pólen de Ribombee\nsao tao nutritivas que às vezes sao\nvendidas como suplementos.
765 Vive na copa das árvores, no coracao da\nselva. Em raras ocasioes, vai à praia\ndisputar um duelo de intelecto com Slowking.
769 Controla quem coloca a mao em sua boca.\nAssim, acumula mais areia para aumentar\no monte que forma seu corpo.
781 A alma de uma alga à deriva nas ondas\nrenasceu como este Pokémon. Para se manter,\nincorpora algas e detritos do fundo do mar.
787 A preguicosa divindade guardia de Ula’ula\nmanda as plantas imobilizarem o rival e\ndá um golpe brutal com os chifres.
824 Seus pelos dourados funcionam como sensores.\nEstica os fios para fora da toca e assim\nvigia os arredores.
826 Basta ferir seu orgulho ou sujar a moeda\nde ouro que tem na testa para que ele\ntenha um ataque de fúria.
831 Como nao consegue disparar rochedos em\nrápida sucessao, às vezes agarra Geodude\npor perto e os lanca a partir do dorso.
839 Com a energia da Megaevolucao, suas asas\nse desenvolvem além do normal. Voa a\ncerca de 30 milhas por hora.
886 A Megaevolucao intensificou muito seu\ninstinto de luta. As marcas amarelas sao\ncicatrizes de inúmeras batalhas.
914 Concentra a energia mental para enfrentar\nos inimigos. Seu estilo de luta se resume\na uma só palavra: implacável.
1013 Zygarde assume esta forma ao reunir cerca\nde 10% de suas células. Corre por terra\na mais de 60 milhas por hora.
1023 Com sua danca hipnotizante, invoca os\nmortos. Da maldade deles extrai o poder\npara amaldicoar os inimigos.'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 dupl={(rs[k]['source'],rs[k]['target']):v for k,v in fix.items()}
 for r in rs:
  pair=r['source'],r['target']
  if pair in dupl:fix[r['id']]=dupl[pair]
 approve(n,fix,'Revisao bilíngue de descricoes da Pokédex e formas, incluindo as unidades de medida da edicao americana.',ids=range(741,1063))
