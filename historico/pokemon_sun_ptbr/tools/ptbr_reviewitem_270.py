from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
rs=read(bank_path('game_text',35))['records']
fix={int(line.split(' ',1)[0]):line.split(' ',1)[1] for line in r'''277 Item para um Pokémon segurar. Fortalece\num golpe a cada uso seguido. O efeito\nacaba quando se usa outro golpe.
278 Item para um Pokémon segurar. Reduz a\nVelocidade. Golpes do tipo Terrestre o\natingem mesmo se for Voador ou levitar.
295 Item para um Pokémon segurar. Carapaca\nabandonada que permite trocar o portador\npor outro Pokémon sem risco de falha.
316 Item para um Pokémon segurar. Incenso de\naroma exótico que deixa o portador\ninchado e lento.
321 Uma espécie de protecao extremamente\nrígida e pesada. Certo Pokémon adora\neste item.
324 Dispositivo transparente repleto de\ndados suspeitos. Ninguém sabe quem\no fabricou.'''.splitlines()}
pairs={}
for r in rs[270:370]:
 if r['status']=='translated':pairs[(r['source'],r['target'])]=fix.get(r['id'],r['target'])
for r in rs:
 if r['status']=='translated' and (r['source'],r['target']) in pairs:fix[r['id']]=pairs[r['source'],r['target']]
approve(35,fix,'Comparacao bilíngue de descricoes de itens e duplicatas, incluindo intensidade, chance, condicoes, duracao e alcance.',ids=set(fix))
