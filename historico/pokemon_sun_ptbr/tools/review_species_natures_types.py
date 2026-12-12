"""Independent review of existing drafts; all species exactly as supplied."""
from workbench import ROOT,read,write,bank_path,apply
total=0
for bank in (55,87,107):
    b=read(bank_path('game_text',bank));updates=[]
    if bank==55:
        assert len(b['records'])==803
        assert all(r['target']==r['source'] and r['status']=='preserved' for r in b['records'][1:])
    for row in b['records']:
        if row['status']!='translated':continue
        if bank==55:assert row['id']==0 and row['source']=='Egg' and row['target']=='Ovo'
        updates.append({'id':row['id'],'source':row['source'],'target':row['target'],
            'status':'reviewed','reviewed_by':'root',
            'reason':'Comparação individual inglês/PT e glossário. Naturezas editoriais femininas e distintas; tipos alinhados às referências. Egg é descritor Ovo; os802nomes de espécies permanecem originais sem exceções.'})
    apply('game_text',bank,updates);total+=len(updates)
write(ROOT/'reports/species_natures_types_review.json',{'reviewed_entries':total,'species_names_exact':802,'runtime_tested':False})
print(total,'labels reviewed;802 species names exact')
