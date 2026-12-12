from survey import *
from pokemon_name_policy import species_names
from functools import cache
import zipfile
protect=set(species_names())|{'Nebby','TO','S.A','Sa'}
base=Path.cwd().parent.parent/'Pokemon_Sun_PTBR_Textos.zip'
policy=Path('tools/text_policy.py')
policy.write_text('''"""Política exclusiva da edição acentuada."""
import unicodedata
POLICY="pt-BR-acentuado-v1"
def normalize_text(s):
    return unicodedata.normalize("NFC",s)
def violations(s):
    return [] if s==normalize_text(s) else ["NFC"]
''','utf8')
special={}
for w in '''sumô pokéfeijões supersônico pokéfeijão tectônica recomposição agarrão hidrocanhão mozão hiperpoções ultrassônicas hiperpoção superpoção superpoções aperfeiçoados reproduções enfraqueça psíquico icônica cabeçazzz peçazzz poderzão desoneração megalançador adormeçam emagreço enrolão esbranquiçada supersônica físicos coçam enriquecerão relaxarão tiozões malvadão inorgânica abraçá ameaçá capitãs coletâneas cresço crianç desembaçar desfaço despedaça disfarçasse embaçados entrelaçamento esboçou estilhaçada esvoaçam forçarmos maiúsc realçaria solaraço ultraespaço nãoooo supõem nagô tão atração atrações canção canções estações estação eão vão são tranç as'''.split():
 if w not in ('tranç','as'):special[old(w)]=w
for w in '''número máximo será possível vídeos último íons vídeo vitória óculos úmido ímpar úmida úmidos úmidas ótimo conteúdo música gerência inglês francês chinês ímpeto sequência você incrível última paciência ímãs'''.split():
 special[''.join(c for c in unicodedata.normalize('NFD',w) if not unicodedata.combining(c))]=w
for w in 'voo enjoo coco bica garoa sa'.split():special[w]=w
@cache
def lookup(w):
 return special.get(w,get(w))
def process(t):
 def replace(m):
  w=m[0]
  if w in protect:return w
  if w.lower()=='faca' and m.string[m.end():].lower().startswith(' de dois'):return w
  new=lookup(w.lower())
  if w.lower()=='to':new='tô'
  assert len(new)==len(w),(w,new)
  return ''.join(a.upper() if b.isupper() else a for a,b in zip(new,w))
 a=b=''
 for s,k in parts(t):
  if k and '://' not in s:
   s=re.sub(r'[^\W\d_]+',replace,s)
  a+=s
  if k==1:
   s=re.sub(r'(?<!\.)\.\.\.(?=[A-ZÁÉÍÓÚÂÊÔÀÇ][a-záéíóúâêôãõç])','... ',s)
   s=re.sub(r'(?<=[a-záéíóúãõêôç]) +(?=[,;])','',s)
   s=re.sub(r'(?<=\w)  +(?=\w)',' ',s)
   s=re.sub(r'(?i)\b(oi|olá|ei|obrigad[oa]|parabéns|obrigadíssim[oa]|desculpe|valeu|até mais|até logo) (?=(?:Hau|Lílian|Nebby|Kukui|Gladio|Guzma|Rotom|Pikachu|Treinador|Professor|amig[oa]|pessoal)\b[!?.])',r'\1, ',s)
   s=re.sub(r'(?i)\b(por favor|aliás|afinal de contas|além disso|apesar disso|no entanto|ou seja|por outro lado|nesse caso) (?!lá\b)(?=[a-záéíóúãõâêôç])',r'\1, ',s)
   s=re.sub(r'(?i)(?<=, )(não é|né|hein)\.$',r'\1?',s)
   s=s.replace('Com cuidado, hein?', 'Com cuidado, hein!')
  b+=s
 b=re.sub(r'(?i)\b(olá|oi|obrigad[oa]|parabéns|valeu|ei|até logo|até mais) (?=\[VAR TRNAME\(\w+\)\][!?.])',r'\1, ',b)
 return b,a!=b
counts=collections.Counter()
with zipfile.ZipFile(base) as z:
 for p in files:
  data=json.loads(z.read('pokemon_sun_ptbr/'+p.as_posix()))
  for r in data['records']:
   t=r['target']
   if r['status']=='preserved':
    r['target']=r['source']
    continue
   result,punct=process(t)
   counts['processed']+=1
   if result!=t:
    counts[data['category']]+=1
    counts['punctuation']+=punct
    r['target']=result
   r['text_policy']='pt-BR-acentuado-v1'
  p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n','utf8')
print(counts)
Path('reports').mkdir(exist_ok=True)
