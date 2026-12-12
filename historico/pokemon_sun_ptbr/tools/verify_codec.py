"""Exhaustive source roundtrip plus changed-length and malformed-input checks."""
from pathlib import Path
import hashlib
import json
import sys

from text_codec import (WORKSPACE, FormatError, parse_string, encode_text, build_garc,
                        inspect_branches, make_branch, decode_text, decode_garc, parse_garc,
                        render_units, control_signature)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    project = WORKSPACE / 'pokemon_sun_ptbr'
    output = project / 'reports'
    output.mkdir(parents=True, exist_ok=True)
    reports = []
    all_branches = []
    total_banks = total_records = 0
    for kind, rel in [('game_text','3'), ('story_text','4')]:
        path = WORKSPACE / 'pokemon_sun_textos' / 'romfs' / 'a' / '0' / rel / '2'
        original = path.read_bytes()
        garc = parse_garc(original)
        bank_bytes = {}
        string_bank_bytes = {}
        records_checked = 0
        branch_count = 0
        for member in garc['members']:
            key = (member['index'], member['subindex'])
            bank = member['data']
            assert not bank.startswith(b'\x11'), 'Unexpected compressed source'
            decoded = decode_text(bank)
            exact = {r['id']: {'code_units': r['code_units']} for r in decoded['records']}
            strings = {r['id']: r['text'] for r in decoded['records']}
            reencoded = encode_text(bank, exact)
            string_encoded = encode_text(bank, strings)
            assert reencoded == bank, f'Exact-unit bank mismatch: {kind} {key}'
            assert string_encoded == bank, f'Canonical string bank mismatch: {kind} {key}'
            for r in decoded['records']:
                units = parse_string(r['text'], r)
                assert units == r['code_units'], f'String parser words mismatch: {kind} {key} {r["id"]}'
                for b in inspect_branches(units):
                    canonical = make_branch(b['code'], b['selector'], *b['alternatives'])
                    b_units = parse_string(canonical)[:-1]
                    start = b['offset']
                    assert b_units == units[start:start+len(b_units)]
                    all_branches.append({'archive':kind,'bank':key[0],'subindex':key[1],
                                         'record':r['id'], **b})
                    branch_count += 1
                records_checked += 1
            bank_bytes[key] = reencoded
            string_bank_bytes[key] = string_encoded
        rebuilt = build_garc(original, bank_bytes)
        rebuilt_strings = build_garc(original, string_bank_bytes)
        assert rebuilt == original, f'GARC exact rebuild differs: {kind}'
        assert rebuilt_strings == original, f'GARC canonical rebuild differs: {kind}'
        final_decoded = decode_garc(rebuilt)
        assert len(final_decoded['members']) == len(garc['members'])
        assert sum(len(m['text_file']['records']) for m in final_decoded['members']) == records_checked
        reports.append({'archive':kind, 'path':str(path), 'source_sha256':sha(original),
                        'rebuilt_sha256':sha(rebuilt), 'bank_count':len(bank_bytes),
                        'record_count':records_checked, 'branches_verified':branch_count,
                        'code_units_roundtrip_binary_identical':True,
                        'canonical_string_roundtrip_binary_identical':True,
                        'rebuilt_garc_binary_identical':True})
        total_banks += len(bank_bytes)
        total_records += records_checked

    # Verify changed lengths and all requested accented characters across both
    # text tables and GARC offsets, while preserving an original nonzero flag.
    original = (WORKSPACE/'pokemon_sun_textos'/'romfs'/'a'/'0'/'3'/'2').read_bytes()
    members = parse_garc(original)['members']
    chosen = None
    for member in members:
        d = decode_text(member['data'])
        for r in d['records']:
            if not r['controls'] and r['reserved']:
                chosen = (member, r)
                break
        if chosen:
            break
    member, r = chosen
    accent_text = 'á à â ã é ê í ó ô õ ú ç Á À Â Ã É Ê Í Ó Ô Õ Ú Ç — ação, coração!'
    rebuilt_bank = encode_text(member['data'], {r['id']: accent_text})
    changed = decode_text(rebuilt_bank)['records'][r['id']]
    assert changed['text'] == accent_text and changed['reserved'] == r['reserved']
    rebuilt = build_garc(original, {(member['index'],member['subindex']): rebuilt_bank})
    reread = decode_garc(rebuilt)
    result_member = next(m for m in reread['members'] if m['index']==member['index'] and m['subindex']==member['subindex'])
    assert result_member['text_file']['records'][r['id']]['text'] == accent_text
    expected_branch = make_branch('GENDBR',255,'amigo','amiga')
    branch = inspect_branches(parse_string(expected_branch))[0]
    assert branch['alternatives'] == ['amigo','amiga'] and branch['lengths'] == [5,5]
    expected_branch2 = make_branch('NUMBRNCH',0,'vitória','vitórias')
    assert inspect_branches(parse_string(expected_branch2))[0]['alternatives'] == ['vitória','vitórias']
    invalid = ['bad\\q', 'bad\\', '[VAR NOTREAL]', '[U+0000]', 'physical\nnewline',
               '[VAR GENDBR(00FF,0A0A)]x', '[VAR TRNAME(10000)]']
    for text in invalid:
        try:
            inspect_branches(parse_string(text))
        except (FormatError, UnicodeError):
            pass
        else:
            raise AssertionError(f'Invalid input accepted: {text!r}')
    report = {'status':'passed','banks':total_banks,'records':total_records,'archives':reports,
              'changed_length_rebuild_test':'passed','nonzero_record_flags_preserved':'passed',
              'accent_utf16_reencode_decode':'passed','accent_font_rendering':'not tested by codec',
              'branch_alternatives_rebuilt':'passed','invalid_inputs_rejected':len(invalid),
              'runtime_tests':False,'notes':['All 898 original banks are uncompressed.',
               'Exact binary equality includes original string padding, table flags and GARC metadata.',
               'Font character mapping and width require a separate font/runtime check.'],
              'references':['https://github.com/kwsch/pk3DS/blob/6daaca934ca2284a73ab743bf89c848c57cd9de1/pk3DS.Core/Structures/TextFile.cs',
                            'https://github.com/abcboy101/poke-corpus/blob/main/src/utils/string/cleanStringPost.ts']}
    (output/'codec_roundtrip.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (output/'source_branches.json').write_text(json.dumps(all_branches,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report,ensure_ascii=True,indent=2))


if __name__ == '__main__':
    main()
