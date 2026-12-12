from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
entries(22,r'''3 UC 01: Symbiont\nInício da missao
4 UC 02: Absorption\nA relacao entre os dois
5 UC 02: Beauty\nA relacao entre os dois
6 UC 03: Lighting\n100kr
7 UC 04: Blade\nDesgarrado
8 UC 04: Blaster\nDesgarrado
9 UC 05: Glutton\n000''','game_text')
moves={r['source']:r['target'] for r in read(bank_path('game_text',113))['records']}
apply('game_text',28,[dict(id=r['id'],source=r['source'],target=moves[r['source']],reason='Nome do Movimento Z correspondente ao banco de golpes 113.') for r in read(bank_path('game_text',28))['records'] if r['status']=='pending'])
