from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from workbench import ROOT,write
from ptbr_review_intro import approve
from text_policy import normalize_text as norm
import re
def get(n):return read(bank_path('game_text',n))['records']
def reference(l):
 a=read(ROOT/'references/pogo_names'/(l+'.json'))['data']
 return dict(zip(a[::2],a[1::2]))
en,pt=reference('en'),reference('pt')
g=read(ROOT/'glossary_categories.json')['entries']
rs=get(116)
assert len(g)==803 and len(rs)==804
assert rs[0]['source']=='????? Pokémon' and rs[0]['target']=='Pokémon ?????'
for i,x in enumerate(g,1):
 assert i==x['id'] and x['en']==en[x['key']]==rs[i]['source']
 v=pt[x['key']]
 if i in (690,691):v='Pokémon '+v
 assert norm(v)==rs[i]['target']==x['rendered_pt']
approve(116,{},'Categoria comparada por ID e por texto às chaves EN/PT da referência local. Casos 0, 690, 691 e 803 conferidos separadamente.')
path=ROOT/'glossary_items.json'
gl=read(path)
a,b,c=get(36),get(37),get(38)
assert len(a)==len(b)==len(c)==len(gl['entries'])==921
rev={230:('Bandana de Foco','Bandanas de Foco'),455:('Flauta Celeste','Flautas Celestes'),543:('Alvo Circular','Alvos Circulares'),766:('Mega Munhequeira','Mega Munhequeiras')}
for i,s in [(56,''),(592,' 2'),(615,' 3')]:
 rev[i]=('Foco Crítico'+s,'Focos Críticos'+s)
fix={36:{},37:{},38:{}}
for i,x in enumerate(gl['entries']):
 assert i==x['id'] and a[i]['source']==x['en']
 assert norm(x['pt'])==a[i]['target'] and norm(x['plural_pt'])==b[i]['target']
 if c[i]['status']=='translated':assert c[i]['target']==make_branch('NUMBRNCH',254,a[i]['target'],b[i]['target'])
 if x['origin']=='preserved_proper_name':assert x['en']==x['pt']
 if re.fullmatch(r'[TH]M\d+',x['en']):
  assert x['pt'][2:]==x['en'][2:] and x['pt'][:2] in ('MT','MO')
  rev[i]=(x['pt'],x['pt'][:2]+'s '+x['pt'][2:])
 if i in rev:
  s,p=rev[i]
  fix[36][i]=s
  fix[37][i]=p
  fix[38][i]=make_branch('NUMBRNCH',254,s,p)
  x.update(pt=s,plural_pt=p)
 x['review_status']='reviewed_terminology' if x['origin']!='technical_placeholder' else 'technical_placeholder'
for n in [36,37,38]:
 approve(n,fix[n],'Nomes comparados ao inglês por família de itens. Singular, plural, nomes próprios e duas alternativas NUMBRNCH conferidos por ID.')
write(path,gl)
for f in sorted((ROOT/'translations').glob('*/*.json')):
 bank=read(f)
 if bank['category']=='game_text' and bank['bank'] in (36,37,38):continue
 updates=[]
 for r in bank['records']:
  t=r['target']
  if r['status']!='translated':continue
  if 'Mega Stone' in r['source']:t=t.replace('Mega Pedra','Megapedra')
  if 'Dire Hit' in r['source']:
   t=t.replace('Crítico Certo','Foco Crítico').replace('Críticos Certos','Focos Críticos').replace('um ou dois Def. Esp. X','uma ou duas Def. Esp. X')
  if t!=r['target']:updates.append(dict(id=r['id'],target=t,source=r['source']))
 if updates:apply(bank['category'],bank['bank'],updates)
