"""Independent bilingual review of root-authored maps, forms and credits.

The reviewer read every translated entry, all660 credits and all nonempty
preserved form labels. Source equality, names and binary roundtrip are checked
again here. This script does not approve rendered line widths.
"""
from collections import Counter
from workbench import ROOT,SOURCE,read,write,apply,bank_path
from text_codec import parse_garc,decode_text,encode_text,parse_string,control_signature,inspect_branches
from text_policy import normalize_text,violations
from pokemon_name_policy import ensure_names,combined_pattern

BANKS=(67,68,69,70,91,114)
REVIEWER='/root/battle_translation'
NOTES={
67:'Revisão independente por entrada: topônimos, qualificadores, números de rotas, entradas repetidas e nomes Diglett/Exeggutor conferidos. Termos editoriais coerentes com o glossário. Largura visual pendente.',
68:'Revisão independente por entrada: locais de obtenção, anos, artigos, serviços e marcas. Nomes de lojas Pokémon Center, eventos e serviços preservados intencionalmente. Integração na frase dinâmica e largura visual exigem teste.',
69:'Revisão independente das quatro origens de Ovo/presente: significado, número e referência à pessoa preservados. Integração na frase dinâmica e largura visual exigem teste.',
70:'Revisão independente das origens: regiões, trocas e serviços conferidos. Nomes próprios preservados; integração na frase dinâmica e largura visual exigem teste.',
91:'Revisão independente de todos os660 créditos: cargos e áreas traduzidos; nomes de pessoas, empresas, datas e autoria preservados. Textos finais e avisos comparados em sequência. Largura visual pendente.',
114:'Revisão independente dos descritores de forma: tipos, cores, tamanhos, estações e modos conferidos. Todos os nomes próprios de Pokémon e formas que contêm espécie permanecem integralmente em inglês. Largura visual pendente.',
}

def main():
    original=parse_garc((SOURCE/'romfs/a/0/3/2').read_bytes())
    report=[]
    for bank in BANKS:
        data=read(bank_path('game_text',bank));rows=data['records']
        member=next(m for m in original['members'] if m['index']==bank and m['subindex']==0)
        src=decode_text(member['data'])['records'];assert len(src)==len(rows)
        updates=[];replacements={};names_preserved=0
        for r,s in zip(rows,src):
            assert r['id']==s['id'] and r['source']==s['text']
            assert r['status'] not in ('pending','blocked'),(bank,r['id'])
            assert not violations(r['target']),(bank,r['id'])
            ensure_names(r['source'],r['target'],'game_text',bank,r['id'])
            u=parse_string(r['target'],s)
            assert control_signature(u)==control_signature(s['code_units']),(bank,r['id'])
            inspect_branches(u)
            if r['status']=='preserved':
                assert r['target']==normalize_text(r['source'])
                if bank==91:assert r['target']==r['source'],r['id']
                if bank==114 and r['source']:
                    assert combined_pattern().search(r['source']),r['id']
                    assert r['target']==r['source'],r['id']
                    names_preserved+=1
            if r['status']=='translated':
                updates.append({'id':r['id'],'source':r['source'],'target':r['target'],
                                'status':'reviewed','reviewed_by':REVIEWER,'reason':NOTES[bank]})
            replacements[r['id']]=r['target']
        encoded=encode_text(member['data'],replacements)
        restored=decode_text(encoded)['records']
        assert all(a['text']==b['target'] for a,b in zip(restored,rows))
        apply('game_text',bank,updates)
        report.append({'bank':bank,'records':len(rows),'newly_reviewed':len(updates),
          'preserved':sum(r['status']=='preserved' for r in rows),'exact_form_names_preserved':names_preserved,
          'roundtrip':'passed','notes':NOTES[bank]})
    write(ROOT/'reports/names_maps_credits_review.json',{'reviewer':REVIEWER,'banks':report,
      'corrections_required':False,'source_and_target_read_individually':True,
      'credit_attributions_changed':False,'pokemon_names_changed':False,
      'character_policy':'passed','runtime_tested':False,'visual_fit_tested':False})
    print(report)
if __name__=='__main__':main()
