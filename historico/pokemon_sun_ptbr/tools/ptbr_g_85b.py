from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
for part in r'''85
185 Acredite se quiser, já fui lutador. Agora mesmo\nparece que voltei aos meus tempos de glória!'''.strip().split('\n#'):
    n,v=part.split('\n',1)
    entries(int(n),v,'game_text')
