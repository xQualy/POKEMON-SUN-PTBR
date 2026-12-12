"""Apply the user's newer instruction at explicitly inspected existing entries."""
from workbench import ROOT,read,write,bank_path,apply
from text_codec import parse_string,control_signature

if __name__=='__main__':
    row=read(bank_path('game_text',55))['records'][772]
    assert row['source']=='Type: Null'
    apply('game_text',55,[{'id':772,'source':'Type: Null','target':'Type: Null','status':'preserved',
        'override_review':True,'reason':'Instrução expressa posterior do usuário: preservar todos os nomes originais dos Pokémon, sem exceção para traduções oficiais.'}])
    restored=['game_text/55/772']
    for bank,ids in {35:[15],38:[2,3,12,13],40:[7],54:[0],59:[2,6]}.items():
        updates=[]
        b=read(bank_path('story_text',bank))
        for i in ids:
            row=b['records'][i]
            assert 'Nebby' in row['source'],(bank,i)
            target=row['target'].replace('Nebulino','Nebby')
            assert control_signature(parse_string(row['source']))==control_signature(parse_string(target))
            updates.append({'id':i,'source':row['source'],'target':target,'status':row['status'],
                'reviewed_by':row['reviewed_by'],'override_review':True,
                'reason':'Revisão anterior mantida; apelido Nebby restaurado conforme ordem posterior de preservar todos os nomes de Pokémon.'})
            restored.append(f'story_text/{bank}/{i}')
        apply('story_text',bank,updates)
    glossary=read(ROOT/'glossary.json')
    for e in glossary['entries']:
        if e['en']=='Type: Null':
            e.update(pt='Type: Null',rendered_pt='Type: Null',origin='user_instruction',
                note='Preservar nome original, conforme instrução posterior; a tradução do TCG não se aplica ao mod.')
    plan=glossary['bank_plans']['55']
    plan['action']='preserve_all_species_names_exactly'
    plan['overrides'].pop('772',None)
    plan['note']='IDs1–802 preservados exatamente. Só Egg é traduzido como descritor Ovo. Esta ordem do usuário prevalece sobre fontes oficiais PT.'
    glossary['pokemon_name_policy']={'all_species':'preserve_original','nicknames':'preserve_original','form_names_containing_species':'preserve_original','egg':'descriptor_not_species'}
    glossary['pending_material_terms']=[s.replace(' e Nebby','') for s in glossary['pending_material_terms']]
    write(ROOT/'glossary.json',glossary)
    supplement=read(ROOT/'glossary_abilities_forms.json')
    if 'nebby' in supplement:
        supplement['nebby'].update(pt='Nebby',origin='user_instruction',note='Apelido original preservado por ordem posterior do usuário.')
    # Supplement layouts can place a standalone named decision outside entries.
    for key,value in supplement.items():
        if isinstance(value,dict) and value.get('en')=='Nebby':
            value.update(pt='Nebby',rendered_pt='Nebby',origin='user_instruction',note='Apelido original preservado por ordem posterior do usuário.')
    write(ROOT/'glossary_abilities_forms.json',supplement)
    write(ROOT/'reports/pokemon_names_restored.json',{'policy':'preserve-original-pokemon-names-v1','restored':restored,
        'parallel_scope':'Story61–160 handled by current story translator; full audit follows.'})
    print(len(restored),'original-name references restored')
