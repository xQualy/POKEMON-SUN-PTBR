"""Preserve eight verified original UI level glyph selectors, not English words."""
from workbench import ROOT,read,write,bank_path,apply
CASES={1:[26],5:[54],6:[16],10:[8],12:[10,11,83],18:[4]}
done=[]
for bank,ids in CASES.items():
    rows=read(bank_path('game_text',bank))['records']
    updates=[]
    for i in ids:
        row=rows[i]
        assert row['source'] in ('L','l')
        updates.append({'id':i,'source':row['source'],'target':row['source'],'status':'preserved',
            'reason':'Seletor de glifo de nível: CMAP da fonte original6/2 mapeia U+004C e U+006C para desenhos Lv. em tamanhos distintos. Atlas extraído e inspecionado; contextos numéricos e slots originais1/2/3 comparados. Não é palavra inglesa traduzível. Fonte e seletor mantidos.'})
        done.append(f'game_text/{bank}/{i}')
    apply('game_text',bank,updates)
write(ROOT/'reports/level_glyphs.json',{'preserved_ids':done,
 'observed':'Original font6/2 U+004C and U+006C render level label Lv.; French font6/3 renders N. for the same selectors.',
 'evidence':['research/ui_markers/glyphs/letter_markers.png','research/font/metrics/06_02.json','reports/ui_marker_language_comparison.json'],
 'format_reference':'https://3dbrew.org/wiki/BCFNT',
 'limitation':'Font selection by each live screen was not traced; evidence is actual static glyph content plus matching UI contexts across language slots.',
 'runtime_tested':False})
print(len(done),'level glyph selectors preserved')
