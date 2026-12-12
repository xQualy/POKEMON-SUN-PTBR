"""Check every existing target against the newest user name-preservation rule."""
from workbench import ROOT,read,write
from pokemon_name_policy import ensure_names,POLICY

checked=0
issues=[]
for path in sorted((ROOT/'translations').rglob('*.json')):
    bank=read(path)
    for row in bank['records']:
        if row['target'] is None:continue
        checked+=1
        try:ensure_names(row['source'],row['target'],bank['category'],bank['bank'],row['id'])
        except ValueError as e:issues.append({'id':f'{bank["category"]}/{bank["bank"]}/{row["id"]}','error':str(e)})
result={'policy':POLICY,'checked_targets':checked,'issues':issues}
write(ROOT/'reports/pokemon_name_audit.json',result)
print(result)
