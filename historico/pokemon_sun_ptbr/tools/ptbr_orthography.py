from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
import re
from workbench import ROOT
from text_codec import control_signature,parse_string,inspect_branches
from text_policy import normalize_text
total=0
for p in sorted((ROOT/'translations').glob('*/*.json')):
 bank=read(p)
 updates=[]
 for r in bank['records']:
  if r['status']!='translated':continue
  t=r['target']
  t=re.sub(r'(?:(?<!\w)|(?<=\\n))([Vv])oce(s?)\b',r'\1ocê\2',t)
  if bank['category']=='game_text':
   if bank['bank']==27:t=t.replace('podera ','poderá ').replace(' varias ',' várias ').replace(' varios',' vários').replace('esta ocupado','está ocupado')
   if bank['bank']==25:t=t.replace('esta desativada','está desativada')
   if bank['bank']==28 and r['id']==51:t=t.replace('AGUA','ÁGUA')
  elif bank['bank'] in (542,544):t=t.replace(' proprio ',' próprio ').replace('Agua, Fogo e Planta','Água, Fogo e Planta')
  if r['target']==t:continue
  assert normalize_text(t)==t
  assert control_signature(parse_string(t))==control_signature(parse_string(r['source']))
  inspect_branches(parse_string(t))
  updates.append(dict(id=r['id'],target=t))
 if updates:apply(bank['category'],bank['bank'],updates)
 total+=len(updates)
print(total)
