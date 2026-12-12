"""Six individually inspected opening-story references to the same story item."""
from workbench import ROOT,read,write,bank_path,apply
from text_codec import parse_string,control_signature

fixes={(38,7):('brilhante','cintilante'),(47,8):('pedra brilhante','pedra cintilante'),
       (53,21):('Pedra Brilhante','Pedra Cintilante'),(53,23):('Pedra Brilhante','Pedra Cintilante'),
       (54,4):('pedra brilhante','pedra cintilante'),(54,5):('pedra brilhante','pedra cintilante')}
changed=[]
for (bank,i),(old,new) in fixes.items():
    row=read(bank_path('story_text',bank))['records'][i]
    assert 'sparkling' in row['source'].lower(),(bank,i)
    if new in row['target']:continue
    assert row['target'].count(old)==1,(bank,i)
    target=row['target'].replace(old,new)
    assert control_signature(parse_string(row['source']))==control_signature(parse_string(target))
    apply('story_text',bank,[{'id':i,'source':row['source'],'target':target,
        'status':'reviewed','reviewed_by':'root','override_review':True,
        'reason':'Revisado em contexto: pedra de Tapu Koko = Pedra Cintilante, distinguindo-a da Pedra Brilhante (Shiny Stone, evolução). Restante da revisão mantido.'}])
    changed.append(f'{bank}/{i}')
write(ROOT/'reports/sparkling_stone_alignment.json',{'changed':changed,'scope':'Opening story, six inspected IDs','reference':'glossary_items.json'})
print(len(changed),'item references aligned')
