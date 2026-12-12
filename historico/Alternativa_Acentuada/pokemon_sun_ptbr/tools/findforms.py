from vocab import *
ls=Path('../palavras.txt').read_text('utf8').splitlines()
for w in ls:
 if old(w)!=w and old(w) in words:dic[old(w)].add(w)
print(len(ls))
print(' '.join('/'.join(dic[w]) for w,n in words.most_common() if w not in cand and dic[w])[:2500])
print(' '.join(w for w,n in words.most_common() if not dic[w] and re.search('ao$|oes$|aes$|ancia|encia|anc|onc|unc|enc|erc|orc|arc|ec[ao]|uc[ao]|ic[ao]|ac[ao]|aco|imo|ano$|ans$|as$',w) and not re.search('as$|ic[ao]$',w))[:2600])
print(collections.Counter(m[0] for t in records() for m in re.finditer(r'(?<!\.)\.\.(?!\.)| [,.!?;:]|[!?:,.](?=[A-Za-z])| {2,}|[¿¡]',t)))
