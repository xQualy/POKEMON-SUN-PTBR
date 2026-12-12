"""Read-only compact battle-source inventory; grouping keeps explicit IDs."""
import re,sys
from workbench import read,bank_path
sys.stdout.reconfigure(encoding='utf-8')
P=re.compile(r'(?P<role>The wild |the wild |The opposing |the opposing |Totem )?(?P<token>\[VAR (?P<kind>PKNICK|PKNAME)\((?P<arg>[0-9A-F]{4})\)\])')
def canonical(s):
    s=s.replace(r'\n',' ')
    s=P.sub(lambda m:'{'+m['kind']+m['arg']+'}',s)
    return re.sub(' +',' ',s)
if __name__=='__main__':
    bank=int(sys.argv[1]); first=int(sys.argv[2]) if len(sys.argv)>2 else 0; last=int(sys.argv[3]) if len(sys.argv)>3 else 9999
    rows=read(bank_path('game_text',bank))['records']
    groups={}
    for r in rows:
        if r['status']=='pending':groups.setdefault(canonical(r['source']),[]).append(r['id'])
    for src,ids in groups.items():
        if first<=ids[0]<=last:print(','.join(map(str,ids))+' | '+src)
