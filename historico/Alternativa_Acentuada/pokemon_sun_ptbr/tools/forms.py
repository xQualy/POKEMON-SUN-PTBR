from vocab import *
freq={w:int(n) for w,n in (l.rsplit(' ',1) for l in Path('../freq.txt').read_text('utf8').splitlines())}
for w in [*freq,*Path('../palavras.txt').read_text('utf8').splitlines()]:
 if w.islower() and old(w)!=w:dic[old(w)].add(w)
def get(w):
 return max(dic[w]|{w},key=lambda v:(freq.get(v,0),v!=w,v))
if __name__=='__main__':
 print(' '.join(get(w) for w,n in words.most_common() if get(w)!=w and (w not in cand or w in freq)))
 print(' '.join(w for w,n in words.most_common() if get(w)==w and (w in cand or re.search('ao$|oes$|aes$|anca|anco|anca|ancia|ancias|ancias|ancia',w))))
 print(' '.join(w for w,n in words.most_common() if not dic[w] and w not in freq and 'c' in w and re.search('c[aou]',w))[:2300])
 print([t for t in records() if re.search(r' [,.!?;:]|[¿¡]',t)][:8])
