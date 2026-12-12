from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
rs=read(bank_path('game_text',112))['records']
fix={int(line.split(' ',1)[0]):line.split(' ',1)[1] for line in r'''1 O usuário golpeia o alvo com a cauda longa,\ncom uma pata dianteira ou algo semelhante.
4 Uma saraivada de socos atinge o alvo\nde duas a cinco vezes seguidas.
5 O alvo recebe um soco com toda a forca\ndos músculos do usuário.
6 Moedas sao atiradas no alvo para causar dano.\nVocê ganha dinheiro após a batalha.
7 Um soco flamejante atinge o alvo\ne pode causar uma queimadura.
8 Um soco gelado atinge o alvo\ne pode congelá-lo.
9 Um soco elétrico atinge o alvo\ne pode deixá-lo paralisado.
13 No segundo turno, laminas de vento atingem\nos Pokémon adversários. A chance de\nacerto crítico é maior.
18 O vento leva o alvo e outro Pokémon entra\nem seu lugar. Encerra a batalha se houver\num único Pokémon selvagem.
21 O usuário golpeia o alvo com uma cauda\nlonga, cipós ou algo semelhante.
23 Uma pata enorme pisa no alvo com forca\ne pode fazê-lo hesitar.
25 O usuário concentra toda a forca muscular\nem um chute contra o alvo.
35 O usuário envolve e aperta o alvo com cipós,\no corpo longo ou algo similar por 4 a 5 turnos.
38 Investida que poe em risco a vida do usuário.\nEle também sofre bastante dano.
46 O alvo foge de medo e outro Pokémon entra\nem seu lugar. Encerra a batalha se houver\num único Pokémon selvagem.
53 Uma rajada intensa de fogo atinge o alvo\ne pode causar uma queimadura.
71 Drena nutrientes do alvo. O usuário recupera\nem PS metade do dano causado.
72 Drena nutrientes do alvo. O usuário recupera\nem PS metade do dano causado.
79 O usuário envolve o alvo em uma grande\nnuvem de pó que induz o sono.'''.splitlines()}
pairs={}
for r in rs[0:91]:
 if r['status']=='translated':pairs[(r['source'],r['target'])]=fix.get(r['id'],r['target'])
for r in rs:
 if r['status']=='translated' and (r['source'],r['target']) in pairs:fix[r['id']]=pairs[r['source'],r['target']]
approve(112,fix,'Comparacao bilíngue de descricoes de golpes e duplicatas, incluindo intensidade, chance, condicoes, duracao e alcance.',ids=set(fix))
