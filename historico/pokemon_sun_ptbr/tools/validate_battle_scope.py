"""Static full-record checks of battle banks15--18; no runtime claim."""
from collections import Counter
import re
from workbench import ROOT,SOURCE,read,write,bank_path
from text_codec import parse_garc,decode_text,encode_text,parse_string,render_units,control_signature,inspect_branches
from text_policy import violations

def main():
    raw=(SOURCE/'romfs/a/0/3/2').read_bytes();garc=parse_garc(raw)
    output=[];role_issues=[];word_issues=[]
    for bank in range(15,19):
        member=next(m for m in garc['members'] if m['index']==bank and m['subindex']==0)
        source=decode_text(member['data']);rows=read(bank_path('game_text',bank))['records']
        assert len(rows)==len(source['records'])
        replacements={}
        for r,s in zip(rows,source['records']):
            assert r['id']==s['id'] and r['source']==s['text']
            if r['status'] in ('pending','blocked'):continue
            target=r['target'];assert not violations(target),(bank,r['id'])
            units=parse_string(target,s)
            assert control_signature(units)==control_signature(s['code_units']),(bank,r['id'])
            inspect_branches(units)
            for token in (r'\n',r'\r',r'\c'):
                assert target.count(token)==r['source'].count(token),(bank,r['id'],token)
            replacements[r['id']]=target
            if bank==15:
                for en,pt in [('wild','selvagem'),('opposing','adversário'),('Totem','Totem')]:
                    if r['source'].count(en)!=target.count(pt):
                        role_issues.append({'bank':bank,'id':r['id'],'en':en,'source':r['source'],'target':target})
            if re.search(r'\b(?:de o|a o|em o|por o) \[VAR',target.replace(r'\n',' ')):
                word_issues.append({'bank':bank,'id':r['id'],'target':target})
        encoded=encode_text(member['data'],replacements)
        decoded=decode_text(encoded)
        for r,s in zip(rows,decoded['records']):
            wanted=r['target'] if r['status'] not in ('pending','blocked') else r['source']
            assert s['text']==wanted,(bank,r['id'])
        output.append({'bank':bank,'record_count':len(rows),'status_counts':dict(Counter(r['status'] for r in rows)),
                       'encoded_bytes':len(encoded),'roundtrip':'passed'})
    assert not role_issues,role_issues
    assert not word_issues,word_issues
    report={'banks':output,'controls':'passed','line_control_counts':'passed','character_policy':'passed',
            'role_counts':'passed','runtime_tested':False,'visual_fit_tested':False,'independent_review':False}
    write(ROOT/'reports/battle_scope_validation.json',report)
    print(report)
if __name__=='__main__':main()
