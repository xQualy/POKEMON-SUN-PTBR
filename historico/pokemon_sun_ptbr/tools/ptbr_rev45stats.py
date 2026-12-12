from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import textwrap,re
fix={}
for r in read(bank_path('game_text',45))['records']:
 t=r['target'].replace('At. Esp.','Atq. Esp.')
 if 238<=r['id']<=315 and 'base' in t:
  t=r'\n'.join(textwrap.wrap(t.replace(r'\n',' ').replace(' base',' de base'),width=43))
 fix[r['id']]=t
approve(45,fix,'Revisao de precos, quantidades, níveis, atributos de base e efeitos de lojas, pratos e treinos.')
