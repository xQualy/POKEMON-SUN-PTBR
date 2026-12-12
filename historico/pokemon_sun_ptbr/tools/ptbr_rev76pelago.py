from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
fix={r['id']:r['target'].replace('At. Esp.','Atq. Esp.').replace(' base',' de base') for r in read(bank_path('game_text',76))['records'] if r['id'] in (*range(86,92),137,*range(142,148))}
approve(76,fix,'Revisao de Poké Pelago, ilhas e suas fases, limites por atividade, itens e efeitos das bebidas.')
