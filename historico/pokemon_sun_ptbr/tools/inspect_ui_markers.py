"""Compare unresolved L/l UI labels with adjacent names in two original slots."""
import sys
from workbench import ROOT,read,write,bank_path
from text_codec import parse_garc,decode_text
sys.stdout.reconfigure(encoding='utf-8')
CASES={1:[26],5:[54],6:[16],10:[8],12:[10,11,83],18:[4]}
sources={2:ROOT.parent/'pokemon_sun_textos/romfs/a/0/3/2',
         1:ROOT/'research/ui_markers/romfs/a/0/3/1',
         3:ROOT/'research/ui_markers/romfs/a/0/3/3'}
observed=[]
for slot,path in sources.items():
    archive=parse_garc(path.read_bytes())
    for bank,ids in CASES.items():
        member=next(m for m in archive['members'] if m['index']==bank and m['subindex']==0)
        records=decode_text(member['data'])['records']
        for i in ids:
            context=[{'id':j,'text':records[j]['text']} for j in range(max(0,i-2),min(len(records),i+3))]
            observed.append({'slot':slot,'bank':bank,'id':i,'text':records[i]['text'],'context':context})
            print(slot,bank,i,context)
write(ROOT/'reports/ui_marker_language_comparison.json',{'observations':observed,
    'method':'Same bank and entry identities in three original GARC slots; context shown for alignment validation.',
    'runtime_tested':False})
