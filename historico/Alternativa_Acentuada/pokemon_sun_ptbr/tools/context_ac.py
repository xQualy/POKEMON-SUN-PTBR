from vocab import *
ts=[re.sub(r'\\[nrc]',' ',t) for t in records()]
for w in 'voce esta so ha la ai sera otimo ultima musica bebe numero possivel ira incrivel ultimo ma ingles video vira maximo vitoria frances es oculos copia baba paciencia po anuncio chines divida joias videos contem conteudo sequencia refugio joia pratico fisicos umido noe gerencia psiquico umida boia impar impeto umidas ions umidos pokemon por fora para da tem vem trancas pico acao louca cacar caca vovo voce'.split():
 m=list(re.finditer(r'.{0,10}\b'+w+r'\b.{0,12}',' | '.join(ts),re.I))
 if m:print(w,len(m),'/'.join(v[0] for v in m[:3]))
