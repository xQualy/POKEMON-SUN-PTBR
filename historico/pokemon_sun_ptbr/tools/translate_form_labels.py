"""Reviewed reference choices for form descriptors; Pokemon names stay exact."""
from collections import defaultdict
from workbench import ROOT,read,write,bank_path,apply
from text_policy import normalize_text
from pokemon_name_policy import combined_pattern

EDITORIAL={
'One form':'Forma única','Red-Striped Form':'Forma de Listras Vermelhas',
'Blue-Striped Form':'Forma de Listras Azuis','Neutral Mode':'Modo Neutro',
'Active Mode':'Modo Ativo','Alola Form':'Forma de Alola','Original Cap':'Boné Original',
'Hoenn Cap':'Boné de Hoenn','Sinnoh Cap':'Boné de Sinnoh','Unova Cap':'Boné de Unova',
'Kalos Cap':'Boné de Kalos','Alola Cap':'Boné de Alola','Eternal Flower':'Flor Eterna',
'Original Color':'Cor Original',
}
OVERRIDES={
'Natural Form':('Forma Natural','https://pokemongo.com/pt-BR/news/fashion-week-2021','Nome publicado diretamente pelo GO; preferido à variante Forma Selvagem no extrato.'),
'Sensu Style':('Estilo Sensu','https://pokemongo.com/pt-BR/news/catch-mastery-oricorio-2026','Nome publicado diretamente pelo GO; mantém o nome do estilo de dança.'),
'Super Size':('Tamanho Extragrande','form_pumpkaboo_super','Variante com concordância correta; extrato gourgeist contém Tamanha, corrigido editorialmente.'),
}

if __name__=='__main__':
    data=read(ROOT/'references/pogo_names/en.json')['data'];en=dict(zip(data[::2],data[1::2]))
    data=read(ROOT/'references/pogo_names/pt.json')['data'];pt=dict(zip(data[::2],data[1::2]))
    ref=defaultdict(list)
    for key,value in en.items():
        if key.startswith('form_') and key in pt:
            ref[value].append((key,' '.join(pt[key].split())))
    b=read(bank_path('game_text',114))
    updates=[]
    decisions={}
    for row in b['records']:
        if row['status']!='pending':continue
        source=row['source']
        if combined_pattern().search(source):
            target=source;status='preserved';origin='user_instruction'
            reason='Nome original de Pokémon ou de forma com espécie, preservado integralmente por instrução expressa do usuário.'
            reference=[]
        else:
            status='translated'
            if source in EDITORIAL:
                target=EDITORIAL[source];origin='editorial';reference=[]
                reason='Descritor de forma traduzido individualmente; nenhum nome de Pokémon alterado.'
            elif source in OVERRIDES:
                target,url,reason=OVERRIDES[source]
                origin='official_game' if url.startswith('https:') else 'game_data_editorial_correction'
                reference=[url]
            else:
                candidates=ref[source]
                assert candidates,source
                values={v for _,v in candidates}
                assert len(values)==1,(source,values)
                target=values.pop();origin='game_data_via_community';reference=[k for k,_ in candidates]
                reason='Par inglês/PT examinado individualmente no extrato GO retido. Somente rótulo de forma; não importa mecânicas do GO. Revisão independente pendente.'
            reason+=' Adequação visual pendente.'
        updates.append({'id':row['id'],'source':source,'target':target,'status':status,'reason':reason})
        decisions[source]={'en':source,'pt':target,'rendered_pt':normalize_text(target),'category':'form',
            'origin':origin,'reference':reference,'note':reason}
    apply('game_text',114,updates)
    write(ROOT/'glossary_forms.json',{'entries':list(decisions.values()),
        'reference_files':['references/pogo_names/en.json','references/pogo_names/pt.json','references/pogo_names/commit.txt'],
        'name_policy':'preserve-original-pokemon-names-v1'})
    write(ROOT/'reports/form_labels_draft.json',{'processed':len(updates),'distinct_labels':len(decisions),'reviewed':False})
    print(len(updates),'form labels processed')
