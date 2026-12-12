import re,sys
from review_battle_groups import canonical,target_view
from workbench import bank_path,read
from ptbr_review_intro import approve
def groups(n):
 g={}
 for r in read(bank_path('game_text',n))['records']:
  if r['status']!='translated':continue
  key=(canonical(r['source']),target_view(r))
  g.setdefault(key,[]).append(r['id'])
 return g
def shr(s):
 return re.sub(r'\{PK(?:NICK|NAME)000([0-9])\}',r'@\1',re.sub(r'\[VAR ([^(\]]+)\(000([0-9])\)\]',r'@\1\2',s))
def show(n,a,b):
 for (s,t),ii in groups(n).items():
  if a<=ii[0]<=b:print(str(ii[0]),shr(s)+'|'+shr(t))
def review(n,a,b,changes,skip=()):
 rows=read(bank_path('game_text',n))['records']
 fix={}
 for (s,t),ii in groups(n).items():
  if a<=ii[0]<=b and ii[0] not in skip:
   for i in ii:
    text=rows[i]['target']
    for old,new in changes.get(ii[0],[]):
     assert old in text,(i,old,text)
     text=text.replace(old,new)
    fix[i]=text
 approve(n,fix,'Revisao bilíngue por mensagem e variantes. Conferidos efeito, quem age e quem recebe o efeito, selvagem, adversário ou Totem.',ids=set(fix))
if __name__=='__main__':
 show(*map(int,sys.argv[1:]))
