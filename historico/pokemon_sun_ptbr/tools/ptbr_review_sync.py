from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
fix={}
rs=read(bank_path('game_text',27))['records']
for i,x,y in [(24,'codigo QR','código QR'),(26,'esta registrado','está registrado'),(33,'registra-lo','registrá-lo'),(34,'usa-la','usá-la'),(35,'concluida','concluída')]:
 fix[i]=rs[i]['target'].replace(x,y)
approve(27,fix,'Revisao bilíngue de menus, etapas, site, registros e falhas de Sincronizacao de Jogo.')
approve(30,{},'Comandos de zoom, camera, rotacao e salvamento de fotos conferidos com o texto original.')
