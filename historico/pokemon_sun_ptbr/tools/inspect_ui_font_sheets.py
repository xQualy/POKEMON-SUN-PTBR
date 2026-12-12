"""Read-only TGLP atlas inspection to identify UI letter-marker glyphs."""
import struct
from workbench import ROOT
from inspect_fonts import parse_font
from text_codec import parse_garc
from decode_text import decompress_lz11
from PIL import Image,ImageDraw

def morton(x,y):
    return sum(((x>>bit)&1)<<(2*bit) | ((y>>bit)&1)<<(2*bit+1) for bit in range(3))

archive=parse_garc((ROOT/'research/font/romfs/a/0/2/5').read_bytes())
dest=ROOT/'research/ui_markers/glyphs';dest.mkdir(parents=True,exist_ok=True)
panels=[]
for member in archive['members']:
    if member['index']!=6:continue
    data=member['data']
    if data[0]==0x11:data=decompress_lz11(data)
    p=data.index(b'TGLP')
    cell_w,cell_h,sheets,max_width=struct.unpack_from('<4B',data,p+8)
    sheet_size,baseline,fmt,cols,rows,width,height,offset=struct.unpack_from('<I6HI',data,p+12)
    print(member['subindex'],cell_w,cell_h,sheets,fmt,cols,rows,width,height,offset)
    if fmt not in (8,9,11):continue
    sheet=data[offset:offset+sheet_size]
    assert sheet_size==width*height*(.5 if fmt==11 else 1)
    atlas=Image.new('RGBA',(width,height))
    pixels=atlas.load()
    for y in range(height):
        for x in range(width):
            index=((y//8)*(width//8)+x//8)*64+morton(x%8,y%8)
            alpha=sheet[index] if fmt==8 else ((sheet[index]&15)*17 if fmt==9 else ((sheet[index//2]>>((index%2)*4))&15)*17)
            lum=(sheet[index]>>4)*17 if fmt==9 else 255
            pixels[x,y]=(lum,lum,lum,alpha)
    atlas.save(dest/f'font6_{member["subindex"]:02d}.png')
    metrics=parse_font(data)['metrics']
    panel=Image.new('RGB',(520,120),'#333333');draw=ImageDraw.Draw(panel)
    draw.text((8,5),f'Original font 6/{member["subindex"]}',fill='white')
    for n,char in enumerate('ILl'):
        metric=metrics.get(f'{ord(char):04X}')
        if not metric:continue
        g=metric['glyph'];col=g%cols;row=(g//cols)%rows
        crop=atlas.crop((col*(cell_w+1)+1,row*(cell_h+1)+1,
                         col*(cell_w+1)+1+cell_w,row*(cell_h+1)+1+cell_h))
        crop=crop.resize((cell_w*4,cell_h*4),Image.Resampling.NEAREST)
        panel.paste(crop,(n*170+8,42),crop)
        draw.text((n*170+8,25),f'U+{ord(char):04X} glyph {g}',fill='white')
    panels.append(panel)
if panels:
    out=Image.new('RGB',(520,len(panels)*120),'#333333')
    for i,panel in enumerate(panels):out.paste(panel,(0,i*120))
    out.save(dest/'letter_markers.png')
