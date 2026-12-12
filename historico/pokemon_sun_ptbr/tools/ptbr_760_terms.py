from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
records=read(bank_path('story_text',760))['records']
corrections={164:'Sobre os Bilhetes Festival',564:r'Usei Aumento de PP em Pokémon\n[VAR NUM9(0006,002C)] vez[VAR NUMBRNCH(0006,0200)]es!',565:r'Usei Aumento de PP em Pokémon\n[VAR NUM9(0006,002C)] vez[VAR NUMBRNCH(0006,0200)]es!'}
apply('story_text',760,[dict(id=i,target=t) for i,t in corrections.items() if records[i]['status']=='translated'])
