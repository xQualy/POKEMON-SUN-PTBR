from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [71]:
 rs=read(bank_path('game_text',n))['records']
 fix={}
 for l in r'''163 Se bem me lembro, o Atq. Esp. é bom, né?
180 Tem dia que a gente dá sorte com o modelo.
185 Beleza é justica! ♪
241 Já é essa hora?! Preciso fazer o jantar!
283 Até que tá bom pra quem faz por hobby.
312 Com a versao 3, dá pra chegar ainda mais\nperto com o zoom! Zzzt!
319 Com a incrível versao 5 do Pokévisor, dá até\npra chamar os Pokémon pra perto! Zz-zzzzzt!\c\nAgora que você botou as patinhazzz na\nversao mais avancada do Pokévisor, vou ter\r\nque te chamar de Pokévisor Pro!\c\nVou até carimbar seu Passaporte de Treinador.\nDê uma olhadinha depois. Zz-zz-zz!
350 Que esperteza! E que fofura!
397 Mandou bem demais nessa foto!
420 Bom lugar pra achar Pokémon do tipo Água.
422 Tem dia que a chuva cria um clima gostoso.
450 Cuidado pra nao ficar sem ter como voltar!
452 Uau... Isso é que é nevasca...
462 Parece que faz um calorao em Alola!
541 Tem muito Pokémon do tipo Inseto por aí?
566 Deve ter Pokémon raros do tipo Água!
586 Acho que vao jogar uma maldicao em você! （・×・）'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['source']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 dupl={(rs[k]['source'],rs[k]['target']):v for k,v in fix.items()}
 for r in rs:
  pair=r['source'],r['target']
  if pair in dupl:fix[r['id']]=dupl[pair]
 approve(n,fix,'Comparacao das reacoes do Pokévisor por cena, hora, clima, pontuacao e recursos de cada versao de Rotom.',ids=range(156,1000))
