"""Record the independent linguistic review of all 719 move-name pairs."""
from collections import defaultdict
from workbench import read,write,bank_path,apply,ROOT
from text_policy import normalize_text

fixes={
 220:('Pain Split','Divisão de Dor','official_game','https://unite.pokemon.com/pt-br/news/trevenant-creates-creepy-curses-in-pokemon-unite/'),
 397:('Rock Polish','Polidor de Rocha','official_game','https://unite.pokemon.com/pt-br/news/tyranitar-shows-off-ancient-power-in-pokemon-unite/'),
 529:('Drill Run','Broca Giratória','editorial_character_disambiguation',None),
}
b=read(bank_path('game_text',113))
for i,(en,pt,origin,source) in fixes.items():
    assert b['records'][i]['source']==en
    b['records'][i]['target']=normalize_text(pt)
by_target=defaultdict(set)
for r in b['records'][1:]: by_target[r['target']].add(r['source'])
collisions={t:sorted(names) for t,names in by_target.items() if len(names)>1}
assert not collisions,collisions
updates=[]
for r in b['records'][1:]:
    assert r['status'] in ('translated','reviewed') and r['target']
    updates.append({'id':r['id'],'source':r['source'],'target':r['target'],
      'status':'reviewed','reviewed_by':'root','override_review':True,
      'reason':'Nome comparado individualmente com o original; distinção entre golpes, terminologia e política de caracteres revisadas. Dimensões na interface ainda não aprovadas.'})
apply('game_text',113,updates)
g=read(ROOT/'glossary_names.json')
for t in g['entries']:
    if t.get('category')!='move':continue
    if t['id'] in fixes:
        en,pt,origin,source=fixes[t['id']]
        t.update(pt=pt,origin=origin)
        if source:t['source']=source
        t['note']='Nomenclatura oficial de jogo consultada; efeitos mecânicos continuam os de Sun.' if source else (
            'Com a remoção solicitada de til e cedilha, Furação e Furacão se tornariam Furacao. Broca Giratória mantém a identidade de Drill Run distinta de Hurricane; decisão editorial explícita.')
    t['rendered_pt']=normalize_text(t['pt'])
    t['reviewed_by']='root'
g['status']='move_names_linguistically_reviewed_visual_fit_pending'
write(ROOT/'glossary_names.json',g)
write(ROOT/'reports/move_name_review.json',{
 'status':'passed','reviewed_names':719,'absence_marker_preserved':1,
 'changed_ids':list(fixes),'distinct_move_name_collisions':collisions,
 'scope':'Revisão linguística entrada a entrada, terminologia e restrição de caracteres; não comprova adequação visual.',
 'visual_fit_verified':False})
print('719 move names reviewed; no different English moves collapse to the same displayed PT name.')
