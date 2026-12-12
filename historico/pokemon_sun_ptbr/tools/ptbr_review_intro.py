from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from text_policy import normalize_text
from text_codec import parse_string,control_signature,inspect_branches
def approve(n,fix,reason,category='game_text',ids=None):
 rows=read(bank_path(category,n))['records']
 updates=[]
 for r in rows:
  i=r['id']
  if r['status']!='translated' or (ids is not None and i not in ids):continue
  t=normalize_text(fix.get(i,r['target']))
  assert control_signature(parse_string(r['source']))==control_signature(parse_string(t)),i
  inspect_branches(parse_string(t))
  updates.append(dict(id=i,source=r['source'],target=t,status='reviewed',reason=reason))
 if updates:apply(category,n,updates,reviewer='Codex / revisao contextual PT-BR')
 print(n,len(updates))
if __name__=='__main__':
 approve(34,{3:'Alola é uma regiao formada por várias ilhas.',4:r'Talvez seja por isso que a regiao está cheia\nde Pokémon raros, né?',5:r'Bom, vou fazer umas perguntas pra poder\napresentar você ao pessoal!',8:'Beleza! Agora escreva seu nome pra mim.',10:r'Entendido, parceiro! Vou avisar o pessoal\ndaqui que você está chegando!',12:r'Esse nome acerta a gente feito um\nRelampago caindo do céu! Uhu!',13:r'Mal posso esperar pra conhecer você\npessoalmente, parceiro!',17:'E aqui em Alola tem Pokémon legais de sobra!',21:r'Alguns de nós até batalham com eles!\nSao os Treinadores Pokémon!',24:r'Rockruff! Dá pra esperar eu terminar de\nfalar pra gente brincar?!'},'Abertura. Voz de Kukui, nome de golpe, acentos e perguntas comparados ao original.')
