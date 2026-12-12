from pathlib import Path
import re,json,collections,unicodedata
def simple(s):return s.translate(str.maketrans('ãõçâôîûúàáíéêó','aocai'[:4]+'oiuuaaieeo'))
def old(s):return s.translate(str.maketrans('ãõçâô','aocao'))
dic=collections.defaultdict(set)
for l in Path('../pt_BR.dic').read_text(encoding='utf8').splitlines():
 w=l.split('/')[0].split()[0] if l.strip() else ''
 if w.islower():
  dic[old(w)].add(w)
  if w.endswith(('a','o','e','u','i')):dic[old(w)+'s'].add(w+'s')
  if w.endswith('ão'):
   for f in ['ões','ãos','ães']:dic[old(w[:-2]+f)].add(w[:-2]+f)
files=sorted(Path('translations').rglob('*.json'))
def records():
 for p in files:
  for r in json.loads(p.read_text('utf8'))['records']:
   if r['status']=='reviewed':yield r['target']
words=collections.Counter(re.findall(r'[^\W\d_]+',re.sub(r'\\[nrc]|\[.*?\]',' ',' '.join(records())).lower()))
cand={w:dic[w] for w in words if dic[w]-{w}}
if __name__=='__main__':
 print(len(words),len(cand))
 print(' '.join(w+':'+','.join(cand[w]) for w,n in words.most_common() if w in cand and len(cand[w])>1)[:1800])
 print(' '.join(w for w,n in words.most_common() if w not in dic and n>=15)[:2200])
