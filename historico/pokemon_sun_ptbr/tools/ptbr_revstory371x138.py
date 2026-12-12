from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [371]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''147 pode aumentar=>podem aumentar
155 Ataque Esp.=>Atq. Esp.
156 Ataque Esp.=>Atq. Esp.
157 Ataque Esp.=>Atq. Esp.
158 Defesa Esp.=>Def. Esp.
159 Defesa Esp.=>Def. Esp.
160 Defesa Esp.=>Def. Esp.
168 @ parecia nao aguentar mais\ntanto calor!/Mas foi só ver você que se animou, hein?@
186 cabana da jangada=>Cabana da Jangada
236 As vezes, Garrafas de Pokéfeijoes chegam\nlevadas pelo mar à praia destas ilhas.=>De vez em quando, o mar traz essas\ngarrafas até as praias daqui.
237 Felicidade comprada muito fácil=>Felicidade comprada por pouco
239 verdade...vou=>verdade... vou
259 Pokébola=>Poké Bola'''.strip().splitlines():
  k,v=l.split(' ',1)
  if '.' in k:
   j,k=k.split('.')
   if int(j)!=n:continue
  i=int(k)
  v=v.replace('~',r'\r\n').replace('/',r'\c\n')
  if '=>' in v:
   a0,b0=v.split('=>',1)
   assert a0 in rs[i]['target'],(n,i)
   fix[i]=rs[i]['target'].replace(a0,b0)
   continue
  vs=iter(re.findall(r'\[VAR [^\]]+\]',rs[i]['target']))
  if '@' in v:v=re.sub('@',lambda m:next(vs),v)
  fix[i]=v
 approve(n,fix,'Revisao bilíngue de diálogos e mensagens em contexto, incluindo sentido, voz e concordancia.',category='story_text',ids=range(138,260))
