"""Preserve original numeric Pokedex units, explicitly required by the brief."""
import re
from workbench import read, bank_path, apply

patterns = {
    115: (re.compile(r'(?:\d+|\?\?\?)\x27(?:\d{2}|\?\?)\x22'),
          'Medida original de altura em pés e polegadas; valores e unidades preservados conforme o pedido, sem conversão.'),
    117: (re.compile(r'(?:\d+\.\d|\?{4}\.\?) lbs\.'),
          'Medida original de massa em libras (lbs.); valores e unidades preservados conforme o pedido, sem conversão.'),
}
for bank,(pattern,reason) in patterns.items():
    b=read(bank_path('game_text',bank))
    updates=[]
    for r in b['records']:
        if r['status']!='pending':continue
        if pattern.fullmatch(r['source']):
            updates.append({'id':r['id'],'source':r['source'],'target':r['source'],
                            'status':'preserved','reason':reason})
        else: print('Needs review',bank,r['id'],repr(r['source']))
    apply('game_text',bank,updates)
    print(bank,len(updates),'numeric records preserved')
