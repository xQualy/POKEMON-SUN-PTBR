from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_review_intro import approve
import re
for n in [196,197,198,199]:
 rs=read(bank_path('story_text',n))['records']
 fix={}
 for l in r'''196.5 O céu vazio se partiu.\nNo alto, uma fenda se abriu.\nDela, uma só fera surgiu,\na fera que devora o sol./O rei de Alola se curvou\nante a fera que como o sol brilhou.\nOs guardioes das ilhas a enfrentaram,\nmas no fim a fera triunfou./A fera que devora o sol\niluminou a linhagem real.\nVitoriosa, trouxe a dádiva da natureza\npara abencoar tudo o que há./A fera do sol e a fera da lua\nse uniram, e em Alola nasceu\num frágil herdeiro que, longe das lutas,\ncada guardiao das ilhas protegeu./Os antigos reis, ao som das flautas,\nderam gracas a Solgaleo.\nNo altar, duas notas em perfeita harmonia\nsoaram, e o silêncio se fez para sempre.
196.6 O céu vazio se partiu.\nNo alto, uma fenda se abriu.\nDela, uma só fera surgiu,\na fera que invoca a lua./O rei de Alola se curvou\nante a fera que toda a luz do céu roubou.\nOs guardioes das ilhas a enfrentaram,\nmas no fim a fera triunfou./A fera que traz a escuridao\ncobriu de sombras a linhagem real.\nVitoriosa, tracou o caminho\nde tudo o que chega ao final./A fera do sol e a fera da lua\nse uniram, e em Alola nasceu\num frágil herdeiro que, longe das lutas,\ncada guardiao das ilhas protegeu./Os antigos reis, ao som das flautas,\nderam gracas a Lunala.\nNo altar, duas notas em perfeita harmonia\nsoaram, e o silêncio se fez para sempre.
197.0 Que placa de ponto de onibus é essa?!\nPequena desse jeito e pesa uma tonelada!@
197.1 Mas essa placa de ponto de onibus vai\nficar irada lá na mansao, mano!@'''.strip().splitlines():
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
 approve(n,fix,'Revisao bilíngue de diálogos e mensagens em contexto, incluindo sentido, voz e concordancia.',category='story_text',ids=range(0,10000))
