"""Pokemon Sun text encoder and GARC repacker, based on retained pk3DS sources.

Uses the existing independently verified decoder. No ROM or source GARC is
modified. Text uses the canonical extraction notation; code_units is lossless.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import struct
import sys

WORKSPACE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(WORKSPACE / 'pokemon_sun_textos' / 'tools'))
from decode_text import (FormatError, VARIABLE_NAMES, GLYPH_MAP, decode_text,
                         decode_garc, parse_garc, render_units)

NAMES = {v: k for k, v in VARIABLE_NAMES.items()}
REMAP = {v: k for k, v in GLYPH_MAP.items()}
BRANCH_CODES = {0x1100, 0x1101}


def require(condition, message):
    if not condition:
        raise FormatError(message)


def utf16_units(text):
    raw = text.encode('utf-16le')
    return list(struct.unpack(f'<{len(raw)//2}H', raw))


def encrypt_units(units, record_id):
    """XOR is symmetric; string index advances the base key modulo 65536."""
    key = (0x7C89 + record_id * 0x2983) & 0xFFFF
    output = bytearray()
    for unit in units:
        require(isinstance(unit, int) and 0 <= unit <= 65535, 'Invalid UTF-16 code unit')
        output.extend(struct.pack('<H', unit ^ key))
        key = ((key << 3) | (key >> 13)) & 0xFFFF
    return bytes(output)


def parse_string(text, template_record=None):
    """Convert canonical text to terminated words; no trimming/normalization.

Template preserves special WAIT/~ count fields. Explicit [U+XXXX] preserves
an exact word. Ordinary known glyphs use the game's documented private codes.
Physical LF/CR is rejected: use the explicit game escape, e.g. backslash+n.
"""
    require(isinstance(text, str), 'Text must be a string')
    units = []
    pos = 0
    special_counts = {}
    if template_record:
        for c in template_record['controls']:
            if c['code'] in (0xBE02, 0xBDFF):
                special_counts.setdefault((c['code'], tuple(c['args'])), []).append(c['count'])
    while pos < len(text):
        char = text[pos]
        pos += 1
        if char == '\\':
            require(pos < len(text), 'Trailing backslash')
            escape = text[pos]
            pos += 1
            escapes = {'n': [10], 'r': [16, 1, 0xBE00], 'c': [16, 1, 0xBE01],
                       '\\': [92], '[': [91]}
            require(escape in escapes, f'Unknown escape: {escape!r}')
            units.extend(escapes[escape])
        elif char == '[':
            end = text.find(']', pos)
            require(end >= 0, 'Unclosed tag')
            tag = text[pos:end]
            pos = end + 1
            glyph = re.fullmatch(r'U\+([0-9A-Fa-f]{4})', tag)
            if glyph:
                unit = int(glyph[1], 16)
                require(unit != 0, 'Embedded terminator is forbidden')
                units.append(unit)
                continue
            special = re.fullmatch(r'(WAIT|~) ([0-9]+)', tag)
            if special:
                code = 0xBE02 if special[1] == 'WAIT' else 0xBDFF
                arg = int(special[2])
                require(arg <= 65535, 'Special argument exceeds uint16')
                counts = special_counts.get((code, (arg,)), [])
                count = counts.pop(0) if counts else 1
                units.extend([16, count, code, arg])
                continue
            variable = re.fullmatch(r'VAR ([A-Za-z0-9]+)(?:\(([0-9A-Fa-f]{4}(?:,[0-9A-Fa-f]{4})*)\))?', tag)
            require(variable is not None, f'Unrecognized tag: [{tag}]')
            name, params = variable.groups()
            if name in NAMES:
                code = NAMES[name]
            else:
                require(re.fullmatch(r'[0-9A-Fa-f]{4}', name) is not None, f'Unknown variable: {name}')
                code = int(name, 16)
            args = [int(s, 16) for s in params.split(',')] if params else []
            count = len(args) + 1
            require(count <= 65535, 'Too many control args')
            require(code not in (0xBE02, 0xBDFF), 'Use canonical WAIT/~ tags')
            units.extend([16, count, code, *args])
        else:
            require(ord(char) >= 32 and char not in '\x7f\r\n', 'Use explicit escapes for control characters')
            units.extend([REMAP[char]] if char in REMAP else utf16_units(char))
    units.append(0)
    rendered = render_units(units)
    require(rendered['terminator_index'] == len(units) - 1, 'Unexpected early terminator')
    return units


def make_branch(code, selector, first, second):
    """Canonical two-way branch: first=male/singular, second=female/plural.

Lengths are UTF-16 words, max 255 each. Nested commands are intentionally
unsupported inside alternatives: all original English branches contain text.
"""
    if isinstance(code, str):
        code = NAMES.get(code, int(code, 16) if re.fullmatch('[0-9A-Fa-f]{4}', code) else -1)
    require(code in BRANCH_CODES, 'Only GENDBR and NUMBRNCH are supported')
    require(0 <= selector <= 65535, 'Invalid branch selector')
    alternatives = [parse_string(part)[:-1] for part in (first, second)]
    require(all(len(p) <= 255 and not any(u in (0, 10, 16) for u in p) for p in alternatives),
            'Branch alternatives must be plain text, at most 255 UTF-16 words')
    packed = len(alternatives[0]) | (len(alternatives[1]) << 8)
    return f'[VAR {VARIABLE_NAMES[code]}({selector:04X},{packed:04X})]{first}{second}'


def inspect_branches(units):
    """Return exact alternatives and validate branch lengths/boundaries."""
    rendered = render_units(units)
    branches = []
    for control in rendered['controls']:
        if control['code'] not in BRANCH_CODES:
            continue
        require(control['count'] == 3 and len(control['args']) == 2, 'Unsupported branch arity')
        first_length = control['args'][1] & 255
        second_length = control['args'][1] >> 8
        start = control['offset'] + 5
        end = start + first_length + second_length
        require(end <= rendered['terminator_index'], 'Branch lengths cross string terminator')
        alternatives = [units[start:start+first_length], units[start+first_length:end]]
        require(not any(u in (0, 10, 16) for part in alternatives for u in part),
                'Branch crosses control boundary or contains unsupported nested command')
        branches.append({'offset': control['offset'], 'code': control['code'],
                         'selector': control['args'][0], 'lengths': [first_length, second_length],
                         'alternatives': [render_units(part + [0])['text'] for part in alternatives]})
    return branches


def control_signature(units, ignore_branch_lengths=True):
    result = []
    for c in render_units(units)['controls']:
        args = c['args'][:1] if ignore_branch_lengths and c['code'] in BRANCH_CODES else c['args']
        result.append((c['code'], c['count'], tuple(args)))
    return result


def encode_text(original, replacements=None, strict_controls=True):
    """Rebuild one text bank. replacements: {id: str | {'code_units': [...]}}.

Missing IDs retain original words. Exact-unit payload includes terminator and
any original internal padding. Nonzero record flags are never regenerated.
New encrypted strings are aligned to 4 bytes with zero bytes outside their
declared lengths, matching observed Sun resources and pk3DS packing.
"""
    decoded = decode_text(original)
    replacements = replacements or {}
    records = decoded['records']
    require(all(isinstance(k, int) and 0 <= k < len(records) for k in replacements), 'Invalid replacement ID')
    section = decoded['metadata']['section_offset']
    header = bytearray(original[:section])
    table = bytearray(4 + 8 * len(records))
    payload = bytearray()
    for record in records:
        value = replacements.get(record['id'])
        if value is None:
            units = record['code_units']
        elif isinstance(value, str):
            units = parse_string(value, record)
        elif isinstance(value, dict) and 'code_units' in value:
            units = list(value['code_units'])
        elif isinstance(value, list):
            units = value
        else:
            raise FormatError(f'Unsupported replacement for {record["id"]}')
        require(len(units) <= 65535, 'String exceeds uint16 length')
        render_units(units)
        inspect_branches(units)
        if strict_controls and value is not None:
            require(control_signature(units) == control_signature(record['code_units']),
                    f'Record {record["id"]}: control code/count/argument sequence changed')
        relative = len(table) + len(payload)
        struct.pack_into('<IHH', table, 4 + 8 * record['id'], relative, len(units), record['reserved'])
        encrypted = encrypt_units(units, record['id'])
        payload.extend(encrypted)
        padding_size = (-len(encrypted)) % 4
        old_end = record['offset'] + record['unit_count'] * 2
        old_next = records[record['id']+1]['offset'] if record['id']+1 < len(records) else len(original)
        old_padding = original[old_end:old_next]
        payload.extend(old_padding if len(old_padding) == padding_size else b'\0' * padding_size)
    total_length = len(table) + len(payload)
    struct.pack_into('<I', header, 4, total_length)
    struct.pack_into('<I', table, 0, total_length)
    return bytes(header + table + payload)


def build_garc(original, replacements=None):
    """Rebuild GARC with replacement bytes keyed by (bank, subindex).

All vectors and IDs are retained; sizes/offsets are recalculated. Archive
alignment and FATO padding are preserved. Existing unchanged content remains
unchanged. Sources here are all uncompressed; compression is not added.
"""
    parsed = parse_garc(original)
    replacements = replacements or {}
    by_key = {(m['index'], m['subindex']): m for m in parsed['members']}
    require(set(replacements) <= set(by_key), 'Replacement GARC member does not exist')
    version = parsed['metadata']['version']
    hsize = 36 if version == 0x600 else 28
    align = struct.unpack_from('<I', original, 32)[0] if version == 0x600 else 4
    require(align > 0 and align <= 0x10000 and align & (align - 1) == 0, 'Invalid GARC alignment')
    count = parsed['metadata']['entry_count']
    header = bytearray(original[:hsize])
    fato = bytearray(b'OTAF' + struct.pack('<IHH', 12+4*count, count, struct.unpack_from('<H', original, hsize+10)[0]))
    entries, payload = bytearray(), bytearray()
    largest, largest_padded = 0, 0
    for index in range(count):
        fato.extend(struct.pack('<I', len(entries)))
        members = [by_key[(index, j)] for j in range(32) if (index, j) in by_key]
        vector = sum(1 << m['subindex'] for m in members)
        entries.extend(struct.pack('<I', vector))
        for member in members:
            key = (index, member['subindex'])
            data = replacements.get(key, member['data'])
            require(isinstance(data, bytes), 'GARC replacement must be bytes')
            start = len(payload)
            padding_size = (-len(data)) % align
            end = start + len(data) + padding_size
            entries.extend(struct.pack('<III', start, end, len(data)))
            payload.extend(data)
            old_pad_start = member['archive_offset'] + member['stored_size']
            old_padding = original[old_pad_start:member['archive_offset']+member['allocated_size']]
            payload.extend(old_padding if len(old_padding) == padding_size else b'\xff' * padding_size)
            largest = max(largest, len(data))
            largest_padded = max(largest_padded, end-start)
    fatb = b'BTAF' + struct.pack('<II', 12+len(entries), len(by_key)) + entries
    fimb = b'BMIF' + struct.pack('<II', 12, len(payload))
    data_offset = len(header) + len(fato) + len(fatb) + len(fimb)
    struct.pack_into('<II', header, 16, data_offset, data_offset + len(payload))
    if version == 0x600:
        struct.pack_into('<III', header, 24, largest_padded, largest, align)
    else:
        struct.pack_into('<I', header, 24, largest)
    result = bytes(header + fato + fatb + fimb + payload)
    rebuilt = parse_garc(result)
    require([(m['index'],m['subindex']) for m in rebuilt['members']] == list(by_key), 'GARC identities changed')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    bank = sub.add_parser('bank', help='Rebuild one text bank from JSON replacement map')
    bank.add_argument('original', type=Path)
    bank.add_argument('replacements', type=Path)
    bank.add_argument('output', type=Path)
    args = parser.parse_args()
    require(args.original.resolve() != args.output.resolve(), 'Never overwrite original bank')
    replacements = json.loads(args.replacements.read_text(encoding='utf-8'))
    rebuilt = encode_text(args.original.read_bytes(), {int(k): v for k,v in replacements.items()})
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(rebuilt)
    print(json.dumps({'size': len(rebuilt), 'sha256': hashlib.sha256(rebuilt).hexdigest()}))


if __name__ == '__main__':
    main()
