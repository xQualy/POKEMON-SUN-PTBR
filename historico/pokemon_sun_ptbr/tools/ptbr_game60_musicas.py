from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
d={r['source']:r['target'] for r in read(bank_path('story_text',0))['records']}
entries(60,'\n'.join(str(i)+' '+d[r['source']] for i,r in enumerate(read(bank_path('game_text',60))['records']) if 88<=i<=106),'game_text')
