from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
approve(16,{6:'Tempestade de Areia',45:r'Por cinco turnos, o Pokémon nao recupera PS\ncom golpes, Habilidade ou itens que segura.',47:r'Certos golpes que normalmente nao afetam\no Pokémon passam a atingi-lo.\nOs aumentos de evasao do Pokémon\nsao ignorados quando ele é atacado.',55:r'Por cinco turnos, o Pokémon nao pode usar\no item que segura e ninguém pode usar\nitens nele.',71:r'Por três turnos, os golpes sempre acertam,\nsalvo os de nocaute em um só golpe.\nGolpes Terrestres nao atingem o Pokémon.',93:r'Pokémon afetados por Aprisionar nao podem\nusar golpes que o usuário de Aprisionar\ntambém conhece.',101:r'Se o adversário fizer o Pokémon desmaiar,\no adversário também desmaia.'},'Condicoes de batalha comparadas com o original. Duracoes, excecoes e nomes conferidos com a lista de golpes.')
approve(49,{64:'Lendário',67:'Água-viva'},'Cores, tons, estampas e nomes dos temas comparados ao original.')
for n in (58,65,82,86,105):approve(n,{},'Nomes e títulos confrontados com o original, glossário de personagens, frutas e montarias.')
q=read(bank_path('game_text',106))['records']
ids={r['id'] for r in q if r['source'] not in ('Pokémon Trainer','Veteran','Swimmer','Ace Trainer','Pokémon Breeder','Backpacker','Scientist','Captain','Dancer','Golfer','Teacher','Cook','Fisherman','Worker','Office Worker','Collector','Bellhop','Janitor','Police Officer','Firefighter','Elite Four','Island Kahuna','Pokémon Professor','Battle Legend','Black Belt')}
approve(106,{78:'Administradora da Equipe Skull'},'Classes de Treinador, duplas, Equipe Skull e especialidades comparadas ao original.',ids=ids)
