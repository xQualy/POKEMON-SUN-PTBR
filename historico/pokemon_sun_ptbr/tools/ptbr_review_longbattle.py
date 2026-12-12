from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
fix={1460:r'A gravidade impediu [VAR PKNICK(0000)]\nde continuar no ar!',1918:r'[VAR PKNICK(0000)] se protegeu só em parte\ne sofreu dano!'}
for j,suf in enumerate(['',' selvagem',' adversário',' Totem']):
 subject=('o ' if j else '')+'[VAR PKNICK(0000)]'+suf
 fix[952+j]=r'Mas '+subject+r'\nnao dorme com essa algazarra!'
 fix[1188+j]=r'Acabou o Bloqueio de Cura\nde '+subject+'!'
 fix[1580+j]=r'As mudancas nos atributos\nde '+subject+' se inverteram!'
for i in fix:fix[i]=fix[i].replace('de o [VAR','do [VAR')
approve(15,fix,'Revisao de mensagens de batalha por tipo de oponente, identificador e efeito.',ids=set(fix))
fix={132:r'Quem ouviu a cancao vai desmaiar\nem três turnos!',136:'Mas faltam PS para criar um substituto!',141:r'Tela de Luz reforcou sua equipe\ncontra golpes especiais!',152:r'Salvaguarda nao protege mais\na equipe adversária!',156:r'A névoa nao protege mais\na equipe adversária!',160:'O Vento de Cauda da equipe rival passou!',161:r'Canto da Sorte protegeu sua equipe\nde acertos críticos!',162:r'Canto da Sorte protegeu a equipe rival\nde acertos críticos!',164:'O Canto da Sorte da equipe rival acabou!',165:r'Espinhos se espalharam pelo chao\nao redor da sua equipe!',167:r'Os espinhos sumiram do chao\nao redor da sua equipe!',182:r'Um arco-íris surgiu no céu\ndo lado da equipe adversária!',188:r'O mar de fogo ao redor da equipe rival\nsumiu!',194:r'A equipe adversária está nervosa demais\npara comer Frutas!',227:r'Uma teia pegajosa cobre o chao\nao redor da sua equipe!',285:r'Ventos fortes e misteriosos protegem\nos Pokémon do tipo Voador!',290:r'A luz intensa do sol nao diminuiu nada!',291:r'Os fortes ventos misteriosos\nenfraqueceram o ataque!',341:r'O Orbe de Adrenalina deixa\no Pokémon selvagem nervoso!'}
approve(17,fix,'Mensagens de campo conferidas quanto a efeito, alvo e sentido da mudanca.',ids=set(fix))
