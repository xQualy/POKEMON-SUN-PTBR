from survey import *
ts=list(records())
ws=collections.Counter(re.findall(r'[^\W\d_]+',' '.join(s for t in ts for s,k in parts(t) if k).lower()))
for w,n in freq.items():
 key=''.join(c for c in unicodedata.normalize('NFD',w) if not unicodedata.combining(c))
 if key in ws and key!=w and get(key)==key and n>freq.get(key,0)*1.5:print(w,end=' ')
print()
for t in ts:
 for m in re.finditer(r'.{0,16}\b(?:coco|sa|nago|bica|marco|louca|calca|por[ãa]o|to|vo|garoa|taca|faca(?! de Dois)|im[aã]s|cano|lanca|a[cç]o|roca)\b.{0,20}',re.sub(r'\\[nrc]',' ',t),re.I):
  if not re.search(r'faca|a[cç]o|lanca',m[0],re.I):print(m[0])
print(set(m[0] for t in ts for m in re.finditer(r'\w+\.[a-zA-Z]+',t)))
