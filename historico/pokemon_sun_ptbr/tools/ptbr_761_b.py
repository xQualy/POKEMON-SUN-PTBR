from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
from ptbr_lines import entries
t={}
for i in range(9):
    t[82+i]=f'Música {i+1}'
    t[91+i]=f'@Música {i+1}@'
for i in range(7):
    t[100+i]=t[107+i]='=Numeracao de estabelecimento com nome dinamico e formatacao original.'
entries(761,'\n'.join(str(i)+' '+x for i,x in t.items()))
