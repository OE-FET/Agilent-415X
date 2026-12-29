"""Restore the byte-exact source LLB from the extracted files in this checkout."""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import struct
import zlib


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def restore(directory):
    layout = json.loads((directory / 'llb-layout.json').read_text(encoding='utf-8'))
    if layout['format'] != 'llb-layout-v1':
        raise ValueError('Unsupported LLB layout')
    skeleton = zlib.decompress(base64.b64decode(layout['skeleton_zlib_base64']))
    output = bytearray()
    cursor = 0
    for member in layout['members']:
        path = directory / member.get('storage_name', member['name'])
        if path.parent != directory:
            raise ValueError(f'Invalid member name: {member["name"]}')
        raw = path.read_bytes()
        if len(raw) != member['size'] or sha256(raw) != member['sha256']:
            raise ValueError(f'Unexpected member bytes: {path.name}')
        gap = member['offset'] - len(output)
        if gap < 0 or cursor + gap > len(skeleton):
            raise ValueError('Invalid member offset')
        output.extend(skeleton[cursor:cursor + gap])
        cursor += gap
        if member['kind'] == 'UCRF':
            payload = raw
        elif member['kind'] == 'CPRF':
            mask = bytearray((len(raw) + 7) // 8)
            values = bytearray()
            if 'original_mask_base64' in member:
                mask = bytearray(base64.b64decode(member['original_mask_base64']))
                values.extend(v for i, v in enumerate(raw) if mask[i // 8] & (1 << (i % 8)))
            else:
                for i, value in enumerate(raw):
                    if value:
                        mask[i // 8] |= 1 << (i % 8)
                        values.append(value)
            payload = struct.pack('>I', len(raw)) + mask + values
        else:
            raise ValueError(f'Unsupported member storage: {member["kind"]}')
        if len(payload) != member['stored_size']:
            raise ValueError(f'Unexpected encoded size: {path.name}')
        output.extend(payload)
    output.extend(skeleton[cursor:])
    if len(output) != layout['original_size'] or sha256(output) != layout['original_sha256']:
        raise ValueError('Restored LLB failed original size or SHA-256 verification')
    return output


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, help='Destination LLB (must not already exist)')
    args = parser.parse_args()
    result = restore(Path(__file__).resolve().parent)
    with args.output.open('xb') as stream:
        stream.write(result)
    print(f'Restored {args.output}: SHA-256 {sha256(result)}')

