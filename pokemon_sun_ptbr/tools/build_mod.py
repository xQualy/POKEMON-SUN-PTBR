"""Build and independently re-read the translated Pokemon Sun LayeredFS resources.

Development builds remain explicitly incomplete under dev_build/. Release mode
refuses every pending, blocked, or unreviewed entry. No source ROM is opened and
no original GARC is written. Run --help for the command interface.
"""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys
import zipfile
from text_policy import normalize_text, violations, POLICY
from pokemon_name_policy import ensure_names

from text_codec import (parse_garc, decode_garc, decode_text, parse_string,
                        render_units, control_signature, inspect_branches,
                        encode_text, build_garc)

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    'game_text': {'path':'a/0/3/2', 'banks':122, 'records':33689,
                 'sha256':'b1befa6e28049024039d415ff9aa9a890f5de5f98ca19fc292bcfecfc066a32f'},
    'story_text': {'path':'a/0/4/2', 'banks':776, 'records':10353,
                  'sha256':'43fa5d3a0bd11183ffbc557635835bf99eb141e6554d0ae200319cef17eeacc6'},
}
STATUSES = {'pending','translated','reviewed','preserved','blocked'}


def sha(data): return hashlib.sha256(data).hexdigest()
def read_json(path): return json.loads(path.read_text(encoding='utf-8-sig'))


def save_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary=path.with_name(path.name+'.tmp')
    temporary.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    temporary.replace(path)


def ensure(condition, message):
    if not condition: raise ValueError(message)


def inspect_project(root, mode):
    source_root=root.parent/'pokemon_sun_textos'
    counts=Counter()
    errors=[]
    snapshots=[]
    prepared=[]
    pending=[]
    chosen_statuses={'reviewed','preserved'} | ({'translated'} if mode=='dev' else set())
    for category, spec in SOURCES.items():
        raw=(source_root/'romfs'/spec['path']).read_bytes()
        ensure(sha(raw)==spec['sha256'],f'{category}: original GARC identity mismatch')
        archive=parse_garc(raw)
        ensure(len(archive['members'])==spec['banks'],f'{category}: source member count mismatch')
        expected_files=set()
        total_records=0
        banks=[]
        for m in archive['members']:
            bank,sub=m['index'],m['subindex']
            ident=f'{category}/{bank}/{sub}'
            ensure(m['data'] and m['data'][0]!=0x11,f'{ident}: unexpected compressed source')
            source=decode_text(m['data'])
            p=root/'translations'/category/f'{bank:04d}_{sub:02d}.json'
            expected_files.add(p.name)
            file_bytes=p.read_bytes()
            snapshots.append({'path':p.relative_to(root).as_posix(),'sha256':sha(file_bytes)})
            translated=json.loads(file_bytes.decode('utf-8-sig'))
            ensure((translated['category'],translated['bank'],translated['subindex'])==(category,bank,sub),
                   f'{ident}: bank identity mismatch')
            ensure(translated['source_sha256']==sha(m['data']),f'{ident}: source bank hash mismatch')
            records=translated['records']
            ensure(len(records)==len(source['records']),f'{ident}: record count mismatch')
            ensure([r['id'] for r in records]==list(range(len(records))),f'{ident}: record IDs/order mismatch')
            total_records+=len(records)
            replacements={}
            expected={}
            for r,original in zip(records,source['records']):
                rid=f'{ident}/{r["id"]}'
                try:
                    ensure(r['source']==original['text'],f'{rid}: original text changed')
                    status=r['status']
                    ensure(status in STATUSES,f'{rid}: unknown status {status!r}')
                    counts[status]+=1
                    ensure(isinstance(r.get('reason'),str) and r['reason'].strip(),f'{rid}: missing status reason')
                    if status in ('pending','blocked'):
                        pending.append({'id':rid,'status':status,'reason':r['reason']})
                    elif status=='translated':
                        pending.append({'id':rid,'status':'translated','reason':'Revisão independente pendente.'})
                    if status=='reviewed':
                        ensure(isinstance(r.get('reviewed_by'),str) and r['reviewed_by'].strip(),f'{rid}: no reviewer')
                    if status=='preserved':
                        ensure(r['target']==normalize_text(r['source']),f'{rid}: preserved entry differs from normalized source')
                    if status not in chosen_statuses:
                        expected[r['id']]=original['text']
                        continue
                    ensure(isinstance(r.get('target'),str),f'{rid}: target is not text')
                    ensure(not violations(r['target']),f'{rid}: target violates user character policy')
                    ensure_names(r['source'],r['target'],category,bank,r['id'])
                    if r['target']==r['source']:
                        expected[r['id']]=original['text']
                        continue
                    units=parse_string(r['target'],original)
                    ensure(control_signature(units)==control_signature(original['code_units']),
                           f'{rid}: control code/count/argument sequence changed')
                    inspect_branches(units)
                    ensure(len(units)<=65535,f'{rid}: text exceeds uint16 word count')
                    replacements[r['id']]=r['target']
                    expected[r['id']]=render_units(units)['text']
                except (ValueError,KeyError,TypeError) as exc:
                    errors.append({'id':rid,'error':str(exc)})
            banks.append({'member':m,'source':source,'replacements':replacements,'expected':expected})
        present_files={p.name for p in (root/'translations'/category).glob('*.json')}
        ensure(present_files==expected_files,f'{category}: unexpected/missing translation bank files')
        ensure(total_records==spec['records'],f'{category}: total records mismatch')
        prepared.append({'category':category,'spec':spec,'raw':raw,'banks':banks})
    ensure(sum(counts.values())==44042,'Original record accounting is not 44,042')
    complete=not any(counts[s] for s in ('pending','blocked','translated'))
    if mode=='release' and not complete:
        errors.append({'id':'project','error':'Release denied: pending, blocked or unreviewed entries remain.'})
    report={'status':'failed' if errors else 'passed','mode':mode,'release_ready':complete and not errors,
            'record_count':44042,'status_counts':dict(counts),'errors':errors,
            'pending_record_count':len(pending),'pending_entries':pending,
            'translation_snapshots':snapshots,
            'reference':{'title_id':'0004000000164800','product_code':'CTR-P-BNDA',
                         'game':'Pokémon Sun (USA)','installed_update_verified':False},
            'runtime_tested':False,'visual_layout_verified':False,
            'limitations':['Verificação estática; nenhuma execução no Azahar comprovada.',
                           'Fontes, textos gráficos e dimensões das caixas exigem validação específica.',
                           'Compatibilidade com atualização instalada ainda não verificada.']}
    return prepared,report


def build(root, mode='dev', validate_only=False, package=False):
    root=Path(root).resolve()
    ensure(not package or mode=='release','Only a complete release may create the final mod ZIP')
    prepared,report=inspect_project(root,mode)
    report_path=root/'reports'/f'build_{mode}.json'
    if report['errors']:
        save_json(report_path,report)
        print(json.dumps({'status':'failed','errors':report['errors'][:20],
                          'error_count':len(report['errors']),'report':str(report_path)},ensure_ascii=True))
        return False
    if validate_only:
        save_json(report_path,report)
        print(json.dumps({'status':'passed','validate_only':True,'counts':report['status_counts']},ensure_ascii=True))
        return True
    outputs=[]
    for prepared_archive in prepared:
        category=prepared_archive['category']
        changed_banks={}
        changed_records=0
        for b in prepared_archive['banks']:
            m=b['member']
            if b['replacements']:
                changed_banks[(m['index'],m['subindex'])]=encode_text(m['data'],b['replacements'],strict_controls=True)
                changed_records+=len(b['replacements'])
        rebuilt=build_garc(prepared_archive['raw'],changed_banks)
        decoded=decode_garc(rebuilt)
        ensure(len(decoded['members'])==len(prepared_archive['banks']),f'{category}: output bank count differs')
        verified_records=0
        for b,new in zip(prepared_archive['banks'],decoded['members']):
            m=b['member']
            ensure((new['index'],new['subindex'])==(m['index'],m['subindex']),f'{category}: output bank IDs differ')
            actual=new['text_file']['records']
            ensure(len(actual)==len(b['source']['records']),f'{category}: output record count differs')
            for original,now in zip(b['source']['records'],actual):
                i=original['id']
                ensure(now['id']==i and now['text']==b['expected'][i],f'{category}/{m["index"]}/{i}: output text differs')
                ensure(now['reserved']==original['reserved'],f'{category}/{m["index"]}/{i}: record flags differ')
                ensure(control_signature(now['code_units'])==control_signature(original['code_units']),
                       f'{category}/{m["index"]}/{i}: output controls differ')
                inspect_branches(now['code_units'])
                if i not in b['replacements']:
                    ensure(now['code_units']==original['code_units'],f'{category}/{m["index"]}/{i}: preserved words differ')
                verified_records+=1
        outputs.append({'category':category,'relative':'romfs/'+prepared_archive['spec']['path'],
                        'data':rebuilt,'sha256':sha(rebuilt),'bytes':len(rebuilt),
                        'changed_records':changed_records,'changed_banks':len(changed_banks),
                        'verified_records':verified_records,'binary_differs':rebuilt!=prepared_archive['raw']})
    # Commit only after BOTH rebuilt archives passed all comparison checks.
    outdir=root/('release_build' if mode=='release' else 'dev_build')
    outdir.mkdir(parents=True,exist_ok=True)
    for output in outputs:
        p=outdir/output['relative']
        p.parent.mkdir(parents=True,exist_ok=True)
        temporary=p.with_name('2.tmp')
        temporary.write_bytes(output['data'])
        temporary.replace(p)
        ensure(sha(p.read_bytes())==output['sha256'],'Written binary checksum mismatch')
    report['outputs']=[{k:v for k,v in output.items() if k!='data'} for output in outputs]
    report['all_output_records_verified']=sum(x['verified_records'] for x in outputs)==44042
    label='VERSÃO DE DESENVOLVIMENTO INCOMPLETA' if mode=='dev' else 'LOCALIZAÇÃO PT-BR — RECURSOS VALIDADOS ESTATICAMENTE'
    (outdir/'LEIA-ME.txt').write_text(label+'\n\n'+
        'Pokémon Sun (USA), Title ID 0004000000164800. Selecione Português no jogo.\n'+
        'A pasta romfs vai diretamente na pasta de mods deste título no Azahar.\n'+
        'Nenhum teste de execução ou garantia de compatibilidade visual é declarado.\n'+
        ('Entradas pendentes continuam em inglês. Este diretório é apenas para desenvolvimento.\n' if mode=='dev' else '')+
        '\nContagem de estados: '+json.dumps(report['status_counts'],ensure_ascii=False)+'\n',encoding='utf-8')
    save_json(report_path,report)
    save_json(outdir/'build_report.json',{k:v for k,v in report.items() if k not in ('pending_entries','translation_snapshots')})
    if package:
        ensure(all(o['binary_differs'] for o in outputs),'Refusing to package original unchanged archive as localization')
        destination=root.parent/'Tradução_Pokemon_Sun_PTBR.zip'
        temporary=destination.with_suffix('.zip.tmp')
        with zipfile.ZipFile(temporary,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
            for output in outputs:
                z.writestr(output['relative'],output['data'])
            z.write(root/'LEIAME.txt','LEIAME.txt')
        with zipfile.ZipFile(temporary) as z:
            ensure(z.testzip() is None,'ZIP integrity check failed')
            for output in outputs:
                ensure(sha(z.read(output['relative']))==output['sha256'],'ZIP binary hash mismatch')
        temporary.replace(destination)
    print(json.dumps({'status':'passed','mode':mode,'release_ready':report['release_ready'],
                      'counts':report['status_counts'],'outputs':report['outputs'],'output_dir':str(outdir)},ensure_ascii=True))
    return True


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=ROOT)
    parser.add_argument('--mode',choices=['dev','release'],default='dev')
    parser.add_argument('--validate-only',action='store_true')
    parser.add_argument('--package',action='store_true',help='Release only: write the final validated mod ZIP')
    args=parser.parse_args()
    try:
        ok=build(args.root,args.mode,args.validate_only,args.package)
    except (OSError,ValueError,KeyError,TypeError) as exc:
        print(json.dumps({'status':'failed','error':str(exc)},ensure_ascii=True))
        ok=False
    sys.exit(0 if ok else 1)
