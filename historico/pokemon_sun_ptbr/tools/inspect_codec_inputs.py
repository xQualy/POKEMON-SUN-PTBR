from pathlib import Path
import json
import struct
from collections import Counter

root = Path(__file__).resolve().parents[2]
for name, rel in [('game_text','3'),('story_text','4')]:
    obj=json.loads((root/'pokemon_sun_textos'/'decoded'/f'{name}.json').read_text(encoding='utf-8'))
    data=(root/'pokemon_sun_textos'/'romfs'/'a'/'0'/rel/'2').read_bytes()
    print(name, 'header', data[:36].hex(), 'compressed', Counter(m['compressed'] for m in obj['members']))
    print('reserved',Counter(r['reserved'] for m in obj['members'] for r in m['text_file']['records']))
    print('padding', Counter(len(r['padding_code_units']) for m in obj['members'] for r in m['text_file']['records']))
    gaps=Counter(); aligns=Counter(); ends=Counter(); sizes=Counter(); glyphs=Counter()
    for m in obj['members']:
        records=m['text_file']['records']
        for i,r in enumerate(records):
            aligns[r['offset']%4]+=1
            end=r['offset']+r['unit_count']*2
            gap=(records[i+1]['offset'] if i+1<len(records) else m['text_file']['metadata']['size'])-end
            gaps[gap]+=1
            glyphs.update(u for u in r['code_units'] if u in (0x202f,0x2026,0x2640,0x2642,0xe07f,0xe08d,0xe08e,0xe08f))
    print('gaps',gaps,'aligns',aligns,'glyphs',glyphs)
    for code in (0x1100,0x1101):
        counts=Counter(); examples=[]
        for m in obj['members']:
            for r in m['text_file']['records']:
                for c in r['controls']:
                    if c['code']==code:
                        counts[(c['count'],len(c['args']))]+=1
                        if len(examples)<4: examples.append((m['index'],r['id'],c,r['text']))
        print(hex(code),counts)
        print(json.dumps(examples,ensure_ascii=True))
