from forms import *
token=re.compile(r'\\[nrc]|\[.*?\]')
def parts(t):
 pos=0
 for m in token.finditer(t):
  yield t[pos:m.start()],1
  yield m[0],0
  pos=m.end()
  if m[0].startswith(('[VAR GENDBR(','[VAR NUMBRNCH(')):
   num=int(m[0][-6:-2],16)
   for n in [num%256,num//256]:
    yield t[pos:pos+n],2
    pos+=n
 yield t[pos:],1
if __name__=='__main__':
 words=collections.Counter(re.findall(r'[^\W\d_]+',' '.join(s for t in records() for s,k in parts(t) if k).lower()))
 print(' '.join(get(w) for w,n in words.most_common() if get(w)!=w and not re.search('ção|ções|são|sões',get(w))))
 print(' '.join(w for w,n in words.most_common() if get(w)==w and (re.search('ao$|oes$|aes$|[ao]nc[ao]|[a-z]ancia|anc[ao]|onc[ao]|[eio]c[oa]|oni[co]|[ao]mi[co]|[ao]ni[ca]|[ao]ti[co]|[ao]ndi|[ao]xi',w)) and w not in freq))
