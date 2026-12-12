from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
a,b=[read(bank_path('game_text',n))['records'] for n in (35,112)]
def en(r):return ' '.join(r['source'].replace(r'\n',' ').split())
m={en(r):r['target'] for r in b if r['status']=='reviewed'}
fix={i:m[en(r)] for i,r in enumerate(a) if r['status']=='translated' and en(r) in m and i in (*range(328,428),618,619,620,690,691,692,693,694,737)}
approve(35,fix,'Mesmo original da descricao revisada do golpe no banco 112. Texto, efeito e quebras sincronizados com a MT ou MO correspondente.',ids=set(fix))
for i in (*range(328,426),618,619,620,690,691,692,693,694,737):
 if i not in fix:print(i,a[i]['source'],'|',a[i]['target'])
