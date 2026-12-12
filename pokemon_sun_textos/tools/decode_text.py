"""Read-only Pokemon Sun/Moon GARC and encrypted text decoder.

Format reference: kwsch/pk3DS commit
6daaca934ca2284a73ab743bf89c848c57cd9de1, GARC.cs and TextFile.cs.
No third-party Python packages required. All decrypted UTF-16 code units are
retained, including terminators and padding, for exact extraction verification.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import struct


class FormatError(ValueError):
    pass


VARIABLE_NAMES = {
    0xFF00: "COLOR", 0x0100: "TRNAME", 0x0101: "PKNAME",
    0x0102: "PKNICK", 0x0103: "TYPE", 0x0105: "LOCATION",
    0x0106: "ABILITY", 0x0107: "MOVE", 0x0108: "ITEM1",
    0x0109: "ITEM2", 0x010A: "sTRBAG", 0x010B: "BOX",
    0x010D: "EVSTAT", 0x0110: "OPOWER", 0x0127: "RIBBON",
    0x0134: "MIINAME", 0x013E: "WEATHER", 0x0189: "TRNICK",
    0x018A: "1stchrTR", 0x018B: "SHOUTOUT", 0x018E: "BERRY",
    0x018F: "REMFEEL", 0x0190: "REMQUAL", 0x0191: "WEBSITE",
    0x019C: "CHOICECOS", 0x01A1: "GSYNCID", 0x0192: "PRVIDSAY",
    0x0193: "BTLTEST", 0x0195: "GENLOC", 0x0199: "CHOICEFOOD",
    0x019A: "HOTELITEM", 0x019B: "TAXISTOP", 0x019F: "MAISTITLE",
    0x1000: "ITEMPLUR0", 0x1001: "ITEMPLUR1", 0x1100: "GENDBR",
    0x1101: "NUMBRNCH", 0x1302: "iCOLOR2", 0x1303: "iCOLOR3",
    **{0x0200 + i: f"NUM{i + 1}" for i in range(9)},
}

# Explicitly documented by pk3DS. Other private-use glyphs remain visible tags.
GLYPH_MAP = {0xE07F: "\u202f", 0xE08D: "…", 0xE08E: "♂", 0xE08F: "♀"}


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise FormatError(message)


def _unpack(fmt: str, data: bytes, offset: int):
    size = struct.calcsize(fmt)
    _require(0 <= offset <= len(data) - size,
             f"Read outside buffer: offset={offset}, size={size}, total={len(data)}")
    return struct.unpack_from(fmt, data, offset)


def _u32(data: bytes, offset: int) -> int:
    return _unpack("<I", data, offset)[0]


def decompress_lz11(data: bytes, max_size: int = 128 * 1024 * 1024) -> bytes:
    """Nintendo LZ11, with source/destination bounds and back-reference checks."""
    _require(len(data) >= 4 and data[0] == 0x11, "Not an LZ11 stream")
    expected = int.from_bytes(data[1:4], "little")
    pos = 4
    if expected == 0:
        expected = _u32(data, pos)
        pos += 4
    _require(expected <= max_size, f"LZ11 output exceeds size limit: {expected}")
    result = bytearray()

    def read_byte() -> int:
        nonlocal pos
        _require(pos < len(data), "Truncated LZ11 stream")
        value = data[pos]
        pos += 1
        return value

    while len(result) < expected:
        flags = read_byte()
        for bit in range(7, -1, -1):
            if len(result) == expected:
                break
            if not flags & (1 << bit):
                result.append(read_byte())
                continue
            first = read_byte()
            kind = first >> 4
            second = read_byte()
            if kind == 0:
                third = read_byte()
                length = ((first & 15) << 4 | second >> 4) + 0x11
                distance = ((second & 15) << 8 | third) + 1
            elif kind == 1:
                third, fourth = read_byte(), read_byte()
                length = ((first & 15) << 12 | second << 4 | third >> 4) + 0x111
                distance = ((third & 15) << 8 | fourth) + 1
            else:
                length = kind + 1
                distance = ((first & 15) << 8 | second) + 1
            _require(distance <= len(result), "LZ11 back-reference before output start")
            _require(len(result) + length <= expected, "LZ11 output exceeds declared size")
            for _ in range(length):
                result.append(result[-distance])
    return bytes(result)


def parse_garc(data: bytes) -> dict:
    """Return archive metadata and all members, each containing a bytes payload."""
    _require(data[:4] == b"CRAG", "Not a little-endian GARC archive")
    header_size, bom, version, sections, payload_offset, file_size = _unpack(
        "<IHHIII", data, 4)
    _require(bom == 0xFEFF, f"Unexpected GARC BOM: {bom:04X}")
    _require(version in (0x0400, 0x0600), f"Unsupported GARC version: {version:04X}")
    _require(header_size == (0x24 if version == 0x0600 else 0x1C),
             "Unexpected GARC header size")
    _require(sections == 4, "Expected four GARC sections")
    _require(file_size == len(data), "GARC declared size differs from supplied bytes")
    fato = header_size
    _require(data[fato:fato + 4] == b"OTAF", "Missing FATO section")
    fato_size, entry_count, _padding = _unpack("<IHH", data, fato + 4)
    _require(fato_size == 12 + 4 * entry_count, "Inconsistent FATO size")
    offsets = _unpack(f"<{entry_count}I", data, fato + 12)
    fatb = fato + fato_size
    _require(data[fatb:fatb + 4] == b"BTAF", "Missing FATB section")
    fatb_size, member_count = _unpack("<II", data, fatb + 4)
    _require(fatb_size >= 12, "Invalid FATB section size")
    fimb = fatb + fatb_size
    _require(data[fimb:fimb + 4] == b"BMIF", "Missing FIMB section")
    fimb_header_size, payload_size = _unpack("<II", data, fimb + 4)
    _require(fimb_header_size == 12, "Unexpected FIMB header size")
    _require(fimb + fimb_header_size == payload_offset, "Inconsistent payload offset")
    _require(payload_offset + payload_size == len(data), "Inconsistent FIMB size")
    members = []
    table_ranges = []
    payload_ranges = []
    for index, relative in enumerate(offsets):
        pos = fatb + 12 + relative
        table_start = pos
        _require(pos + 4 <= fimb, f"FATB entry {index} outside section")
        vector = _u32(data, pos)
        pos += 4
        for subindex in range(32):
            if not vector & (1 << subindex):
                continue
            _require(pos + 12 <= fimb, f"FATB member {index}/{subindex} outside section")
            start, end, length = _unpack("<III", data, pos)
            pos += 12
            _require(start <= end <= payload_size and length <= end - start,
                     f"Invalid member range: {index}/{subindex}")
            absolute = payload_offset + start
            member_data = data[absolute:absolute + length]
            members.append({
                "index": index, "subindex": subindex,
                "archive_offset": absolute, "stored_size": length,
                "allocated_size": end - start,
                "sha256": hashlib.sha256(member_data).hexdigest(),
                "data": member_data,
            })
            if end > start:
                payload_ranges.append((start, end))
        table_ranges.append((table_start, pos))
    _require(len(members) == member_count, "GARC member count mismatch")
    for ranges, description in ((table_ranges, "FATB"), (payload_ranges, "payload")):
        ranges.sort()
        for previous, current in zip(ranges, ranges[1:]):
            _require(previous[1] <= current[0], f"Overlapping GARC {description} ranges")
    return {
        "metadata": {"version": version, "entry_count": entry_count,
                     "member_count": member_count, "file_size": file_size,
                     "payload_offset": payload_offset,
                     "sha256": hashlib.sha256(data).hexdigest()},
        "members": members,
    }


def decrypt_units(data: bytes, line_index: int) -> list[int]:
    _require(len(data) % 2 == 0, "Odd encrypted string length")
    key = (0x7C89 + line_index * 0x2983) & 0xFFFF
    result = []
    for (encrypted,) in struct.iter_unpack("<H", data):
        result.append(encrypted ^ key)
        key = ((key << 3) | (key >> 13)) & 0xFFFF
    return result


def render_units(units: list[int]) -> dict:
    """Render decoded words with identifiable controls and safe unknown glyphs."""
    pieces, controls, unknown = [], [], []
    pos = 0
    terminator = None
    while pos < len(units):
        unit = units[pos]
        start = pos
        pos += 1
        if unit == 0:
            terminator = start
            break
        if unit == 0x10:
            _require(pos + 2 <= len(units), "Truncated control header")
            count, variable = units[pos:pos + 2]
            pos += 2
            _require(count >= 1, "Control has zero word count")
            # pk3DS treats these two arguments specially, including files where
            # the count does not include their extra parameter.
            arg_count = 1 if variable in (0xBE02, 0xBDFF) else count - 1
            _require(pos + arg_count <= len(units), "Truncated control arguments")
            args = units[pos:pos + arg_count]
            pos += arg_count
            name = VARIABLE_NAMES.get(variable, f"{variable:04X}")
            if variable == 0xBE00 and not args:
                rendered = "\\r"
            elif variable == 0xBE01 and not args:
                rendered = "\\c"
            elif variable == 0xBE02:
                rendered = f"[WAIT {args[0]}]"
            elif variable == 0xBDFF:
                rendered = f"[~ {args[0]}]"
            else:
                suffix = "(" + ",".join(f"{x:04X}" for x in args) + ")" if args else ""
                rendered = f"[VAR {name}{suffix}]"
            controls.append({"offset": start, "count": count,
                             "code": variable, "args": args,
                             "rendered": rendered})
            pieces.append(rendered)
        elif unit in GLYPH_MAP:
            pieces.append(GLYPH_MAP[unit])
        elif unit == 10:
            pieces.append("\\n")
        elif unit == 9:
            pieces.append("[U+0009]")
        elif unit == 0x5C:
            pieces.append("\\\\")
        elif unit == 0x5B:
            pieces.append("\\[")
        elif 0xD800 <= unit <= 0xDBFF and pos < len(units) and 0xDC00 <= units[pos] <= 0xDFFF:
            low = units[pos]
            pos += 1
            pieces.append(chr(0x10000 + ((unit - 0xD800) << 10) + low - 0xDC00))
        elif unit < 32 or 0x7F <= unit < 0xA0 or 0xD800 <= unit <= 0xF8FF or unit in (0xFFFE, 0xFFFF):
            pieces.append(f"[U+{unit:04X}]")
            unknown.append({"offset": start, "code_unit": unit})
        else:
            pieces.append(chr(unit))
    _require(terminator is not None, "String lacks a terminator")
    return {"text": "".join(pieces), "terminator_index": terminator,
            "padding_code_units": units[terminator + 1:],
            "controls": controls, "unknown_glyphs": unknown}


def decode_text(data: bytes) -> dict:
    """Decode one extracted text member into metadata and ordered records."""
    sections, line_count, total_length, initial_key, section_offset = _unpack(
        "<HHIII", data, 0)
    _require(sections == 1, f"Expected one text section, found {sections}")
    _require(initial_key == 0, "Unexpected text initial key")
    _require(section_offset >= 16, "Text section overlaps header")
    _require(section_offset + total_length == len(data), "Text total length mismatch")
    _require(_u32(data, section_offset) == total_length, "Text section length mismatch")
    table_end = section_offset + 4 + line_count * 8
    _require(table_end <= len(data), "Text record table outside member")
    records = []
    for index in range(line_count):
        relative, unit_count, reserved = _unpack("<IHH", data, section_offset + 4 + index * 8)
        absolute = section_offset + relative
        _require(absolute >= table_end and absolute + unit_count * 2 <= len(data),
                 f"Text record {index} outside data region")
        _require(absolute % 2 == 0, f"Text record {index} is unaligned")
        units = decrypt_units(data[absolute:absolute + unit_count * 2], index)
        rendered = render_units(units)
        records.append({"id": index, "offset": absolute,
                        "unit_count": unit_count, "reserved": reserved,
                        "code_units": units, **rendered})
    return {"metadata": {"line_count": line_count, "sections": sections,
                         "section_offset": section_offset, "size": len(data),
                         "sha256": hashlib.sha256(data).hexdigest()},
            "records": records}


def decode_garc(data: bytes) -> dict:
    """Decode every GARC member. Fail explicitly rather than omit bad records."""
    parsed = parse_garc(data)
    for member in parsed["members"]:
        payload = member.pop("data")
        member["compressed"] = bool(payload and payload[0] == 0x11)
        if member["compressed"]:
            payload = decompress_lz11(payload)
        try:
            member["text_file"] = decode_text(payload)
        except (ValueError, struct.error) as error:
            raise FormatError(f"Member {member['index']}/{member['subindex']}: {error}") from error
    return parsed


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Extracted text GARC")
    parser.add_argument("output", type=Path, help="Complete decoded JSON")
    args = parser.parse_args()
    result = decode_garc(args.input.read_bytes())
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"members": len(result["members"]),
                      "records": sum(len(m["text_file"]["records"]) for m in result["members"]),
                      "output": str(args.output)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
