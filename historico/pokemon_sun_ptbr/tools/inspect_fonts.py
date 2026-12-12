"""Inspect the actual supplied ROM's fonts, Unicode coverage and glyph advances.

Structure reference: https://github.com/tylergraydev/usum-onescreen/blob/main/docs/GAME-ASSETS.md
Path borrowed as a candidate from USUM, then validated on the actual Sun archive.
"""
import hashlib
import json
from pathlib import Path
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / 'pokemon_sun_textos' / 'tools'))
from decode_text import parse_garc, decompress_lz11


def u16(data, p): return struct.unpack_from('<H', data, p)[0]
def u32(data, p): return struct.unpack_from('<I', data, p)[0]


def parse_font(data):
    assert data[:4] in (b'FFNT', b'CFNT')
    assert u16(data, 4) == 0xFEFF
    f = data.index(b'FINF')
    # v4 FINF: header 8 bytes, type/height/width/ascent, linefeed/replacement,
    # default left/width/advance/encoding, pointers to TGLP/CWDH/CMAP.
    tglp, cwdh, cmap = struct.unpack_from('<III', data, f + 20)
    assert data[tglp-8:tglp-4] == b'TGLP'
    mapping, widths = {}, {}
    seen = set()
    while cwdh:
        assert cwdh not in seen
        seen.add(cwdh)
        assert data[cwdh-8:cwdh-4] == b'CWDH'
        first, last, nxt = struct.unpack_from('<HHI', data, cwdh)
        for i in range(first,last+1):
            widths[i] = struct.unpack_from('<bBB', data, cwdh+8+(i-first)*3)
        cwdh = nxt
    seen = set()
    while cmap:
        assert cmap not in seen
        seen.add(cmap)
        assert data[cmap-8:cmap-4] == b'CMAP'
        first,last,method,reserved,nxt = struct.unpack_from('<HHHHI',data,cmap)
        p = cmap+12
        if method == 0:
            base = u16(data,p)
            mapping.update({c:base+c-first for c in range(first,last+1)})
        elif method == 1:
            mapping.update({c:u16(data,p+2*(c-first)) for c in range(first,last+1)
                            if u16(data,p+2*(c-first)) != 0xFFFF})
        elif method == 2:
            count = u16(data,p)
            for i in range(count):
                c,g = struct.unpack_from('<HH',data,p+2+4*i)
                mapping[c]=g
        else: raise ValueError(f'Unknown CMAP method {method}')
        cmap=nxt
    required='áàâãéêíóôõúçÁÀÂÃÉÊÍÓÔÕÚÇ'
    return {'sha256':hashlib.sha256(data).hexdigest(), 'glyph_count':len(widths),
            'unicode_mapping_count':len(mapping), 'line_feed':u16(data,f+12),
            'cell_width':data[tglp], 'cell_height':data[tglp+1],
            'required_accents':{ch:{'glyph':mapping.get(ord(ch)),
                 'advance':widths.get(mapping.get(ord(ch)),[None,None,None])[2]} for ch in required},
            'metrics':{f'{c:04X}':{'glyph':g, 'left':widths[g][0],
                     'ink_width':widths[g][1],'advance':widths[g][2]}
                     for c,g in mapping.items() if g in widths}}


if __name__ == '__main__':
    archive=ROOT/'research/font/romfs/a/0/2/5'
    garc=parse_garc(archive.read_bytes())
    reports=[]
    metrics_dir=ROOT/'research/font/metrics'
    metrics_dir.mkdir(parents=True,exist_ok=True)
    for m in garc['members']:
        data=m['data']
        if data[0]==0x11: data=decompress_lz11(data)
        if data[:4] not in (b'FFNT',b'CFNT'):
            print(m['index'],data[:8].hex()); continue
        info=parse_font(data)
        metrics=info.pop('metrics')
        (metrics_dir/f'{m["index"]:02d}_{m["subindex"]:02d}.json').write_text(json.dumps(metrics),encoding='utf-8')
        info['member']=m['index']
        info['subindex']=m['subindex']
        reports.append(info)
    report={'source':'romfs/a/0/2/5','fonts':reports,
      'runtime_font_selection_verified':False,
      'limitation':'Cobertura e métricas extraídas das fontes reais; seleção de fonte, escala e limites de cada caixa ainda exigem validação por interface.'}
    (ROOT/'reports').mkdir(exist_ok=True)
    (ROOT/'reports/font_coverage.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'fonts':len(reports),'coverage':[{ 'member':f['member'],
          'missing':[c for c,x in f['required_accents'].items() if x['glyph'] is None]} for f in reports]}))
