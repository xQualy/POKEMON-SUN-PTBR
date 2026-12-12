from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
rs=read(bank_path('game_text',112))['records']
fix={int(line.split(' ',1)[0]):line.split(' ',1)[1] for line in r'''537 O usuário se encolhe e rola por cima do alvo\npara esmagá-lo. Pode fazê-lo hesitar.
547 O usuário entoa uma cancao antiga que atinge\no coracao dos adversários que a ouvem\ne pode fazê-los adormecer.
554 No segundo turno, um vento gelado envolve\no alvo e pode causar uma queimadura.
558 O usuário faz cair uma chama gigante. Sob a\ninfluência de um raio enorme, o poder aumenta.
559 O usuário faz cair um raio gigante. Sob a\ninfluência de uma chama enorme, o poder aumenta.
561 Um tatame serve de escudo contra golpes que\ncausam dano ao usuário e aos aliados.\nNao bloqueia golpes de status.
564 Uma teia pegajosa envolve a equipe adversária\ne reduz a Velocidade dos Pokémon rivais\nque entram na batalha.
576 Inverte todas as mudancas de atributos do\nalvo. Aumentos viram reducoes e vice-versa.
578 Um poder misterioso protege o usuário e\nseus aliados de golpes de status, mas nao\nde golpes que causam dano.
580 Por cinco turnos, a grama fortalece golpes\nde Planta e restaura um pouco dos PS dos\nPokémon no chao a cada turno.
583 O usuário ataca com uma brincadeira bruta\nque pode reduzir o Ataque do alvo.
589 O usuário faz amizade com o alvo, que perde\na vontade de lutar e tem o Ataque reduzido.
599 Um líquido venenoso banha os adversários.\nQuem já estiver envenenado perde Ataque,\nAtq. Esp. e Velocidade.
602 Campos magnéticos aumentam a Defesa e a\nDef. Esp. dos Pokémon aliados que têm a\nHabilidade Mais ou a Habilidade Menos.'''.splitlines()}
pairs={}
for r in rs[531:603]:
 if r['status']=='translated':pairs[(r['source'],r['target'])]=fix.get(r['id'],r['target'])
for r in rs:
 if r['status']=='translated' and (r['source'],r['target']) in pairs:fix[r['id']]=pairs[r['source'],r['target']]
approve(112,fix,'Comparacao bilíngue de descricoes de golpes e duplicatas, incluindo intensidade, chance, condicoes, duracao e alcance.',ids=set(fix))
