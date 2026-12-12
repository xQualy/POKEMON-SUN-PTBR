from story_batch import put
from workbench import read,bank_path,apply
from text_codec import make_branch
import re
from story_batch import parse_string,control_signature,inspect_branches,normalize_text
def entries(n,s,category='story_text'):
    records=read(bank_path(category,n))['records']
    updates=[]
    for line in s.strip().splitlines():
        if not line.strip():continue
        key,v=line.split(' ',1)
        ids=list(map(int,key.split(',')))
        for i in ids:
            r=records[i]
            if r['status']!='pending':continue
            src=r['source']
            assert src==records[ids[0]]['source'],i
            u={'id':i,'source':src}
            if v.startswith('='):
                u.update(target=src,status='preserved',reason=v[1:] or 'Sequencia de comandos sem texto traduzível.')
                if v=='=':assert not re.sub(r'\[VAR [^\]]+\]|\\[nrc]|\W','',src),src
            else:
                vars=iter(re.findall(r'\[VAR [^\]]+\]',src))
                def expand(m):
                    var=next(vars)
                    if 'BR(' in var or 'NUMBRNCH' in var:
                        assert m[1] is not None,(i,var)
                        return make_branch(var[5:var.index('(')],int(var.split('(')[1][:4],16),m[1],m[2])
                    assert m[1] is None
                    return var
                t=normalize_text(re.sub(r'@(?:\{([^|}]*)\|([^}]*)\})?',expand,v.replace('(@_@)','{eyes}')).replace('{eyes}','(@_@)'))
                assert next(vars,None) is None,(i,v)
                assert control_signature(parse_string(t))==control_signature(parse_string(src)),(i,t)
                inspect_branches(parse_string(t))
                u['target']=t
            updates.append(u)
    apply(category,n,updates)
    print(category,n,len(updates))

def listing(n,a,b,category='story_text'):
    groups={}
    for r in read(bank_path(category,n))['records'][a:b]:
        if r['status']=='pending':groups.setdefault(r['source'],[]).append(str(r['id']))
    for s,ids in groups.items():
        print(','.join(ids),re.sub(r'\[VAR (?!(?:GENDBR|NUMBRNCH))([^\](]+)[^\]]*\]',lambda m:'@'+m[1],s))
