from vocab import *
pairs=set()
for p in files:
 for r in json.loads(p.read_text('utf8'))['records']:
  if r['status']!='reviewed':continue
  s,t=[re.sub(r'(?:\[VAR 0114.*?\]|\\[crn])+$','',r[k]) for k in ['source','target']]
  if s.endswith('?') and not t.endswith(('?','!','...','”','♪')):pairs.add((s[-32:],t[-40:]))
  if re.search(r'\b(?:vou|vai|quero|posso|vamos|pode|para|quer|preciso|poder|tentar|conseguir|devo|tente|consegue) por\b|\b(?:Tranca|Ambar|Fas|Caca|[Ff]aca|Taca|Cacada|Bencao)\b',re.sub(r'\\[nrc]',' ',t)) and not re.search('Faca|faca|Fas|Caca',t): print(t[-95:])
print(len(pairs),sorted(pairs)[:18])
