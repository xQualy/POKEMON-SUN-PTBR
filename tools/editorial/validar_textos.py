"""Validação textual pelo codec real; não reconstrói ROM/GARC nem testa layout."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'pokemon_sun_ptbr/tools'))
from text_codec import parse_string, inspect_branches, control_signature, render_units
from text_policy import violations

def sha(value):
    return hashlib.sha256(value.encode('utf-8')).hexdigest()

def validate(source, target):
    result = {'runtime_tested': False, 'layout_pendente': True,
              'validacao_binaria_garc': False}
    try:
        a, b = parse_string(source), parse_string(target)
        result.update(codec_parse_ok=True,
                      roundtrip_original=render_units(a)['text'] == source,
                      roundtrip_alvo=render_units(b)['text'] == target,
                      comandos_compativeis=control_signature(a) == control_signature(b),
                      ramificacoes_original=inspect_branches(a),
                      ramificacoes_alvo=inspect_branches(b),
                      unicode_nfc_ok=not violations(target),
                      quebras_original=source.count('\\n'), quebras_alvo=target.count('\\n'),
                      quebras_iguais=source.count('\\n') == target.count('\\n'))
    except Exception as exc:
        result.update(codec_parse_ok=False, erro=str(exc))
    return result

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--fila', required=True)
    parser.add_argument('--saida', required=True)
    args = parser.parse_args()
    queue = json.loads((ROOT / args.fila).read_text(encoding='utf-8'))
    cache, records = {}, []
    for task in queue['tarefas']:
        for address in task['enderecos']:
            category, bank, sub, row_id = address.split('/')
            rel = f'pokemon_sun_ptbr/translations/{category}/{int(bank):04d}_{int(sub):02d}.json'
            if rel not in cache:
                cache[rel] = {r['id']: r for r in json.loads((ROOT / rel).read_text(encoding='utf-8'))['records']}
            row = cache[rel][int(row_id)]
            records.append({'text_id': address, 'sha256_original_utf8': sha(row['source']),
                            'sha256_alvo_utf8': sha(row['target']), **validate(row['source'], row['target'])})
    data = {'schema': 1, 'escopo': 'Parsing, roundtrip textual, controles e NFC; não é teste visual/binário GARC.',
            'ferramentas': {str(p.relative_to(ROOT)).replace('\\','/'): hashlib.sha256(p.read_bytes()).hexdigest()
                           for p in [ROOT/'pokemon_sun_ptbr/tools/text_codec.py', ROOT/'pokemon_sun_textos/tools/decode_text.py', ROOT/'pokemon_sun_ptbr/tools/text_policy.py']},
            'total': len(records), 'falhas_parse': sum(not r['codec_parse_ok'] for r in records),
            'diferencas_quebras': sum(not r.get('quebras_iguais', False) for r in records), 'registros': records}
    dest = ROOT / args.saida
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k:v for k,v in data.items() if k not in ('registros','ferramentas')}, ensure_ascii=False))

if __name__ == '__main__':
    main()
