"""Compact original/translation view for entry-by-entry linguistic review."""
import sys
from workbench import read,bank_path
sys.stdout.reconfigure(encoding='utf-8')
cat,bank=sys.argv[1],int(sys.argv[2])
if len(sys.argv)>3 and sys.argv[3]=='--banks':
    for n in range(bank,int(sys.argv[4])+1):
        print(f'BANK {cat}/{n}')
        for r in read(bank_path(cat,n))['records']:
            if r['status'] in ('translated','blocked'):
                print(f'{r["id"]} | {r["source"]} -> {r["target"]}')
    sys.exit(0)
first=int(sys.argv[3]) if len(sys.argv)>3 else 0
last=int(sys.argv[4]) if len(sys.argv)>4 else 99999
for r in read(bank_path(cat,bank))['records'][first:last+1]:
    print(f'{r["id"]} | {r["source"]} -> {r["target"]}')
