"""The game's own sizes of every texture the season data replaces, as they were when
the data was made: the plugin compares them with the game it runs in and leaves a
texture alone that the game has changed since (it would show an outdated picture, or
worse with another size).

  python originals.py <archive_index.json of the game the data was made from> [<a later index to compare>]

Writes build/season_data/originals.txt (shipped with the data from now on) and
asi/src/originals_data.inc (the same table for the data already released, told by the
size and hash of its seasons.idx).
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
IDX = os.path.join(HERE, '..', 'build', 'season_data', 'seasons.idx')
OUT_TXT = os.path.join(HERE, '..', 'build', 'season_data', 'originals.txt')
OUT_INC = os.path.join(HERE, '..', 'asi', 'src', 'originals_data.inc')
LINE = re.compile(rb'"ArchiveId":"([^"]+)".*?"RelativePath":"([^"]+)","PackedSize":(\d+),"UnpackedSize":(\d+)')


def fnv64(data):
    h = 0xCBF29CE484222325
    for b in data:
        h = ((h ^ b) * 0x100000001B3) & 0xFFFFFFFFFFFFFFFF
    return h


def sizes(index, wanted):
    """{(group, path): (packed, unpacked)} for the wanted paths."""
    out = {}
    with open(index, 'rb') as f:
        for line in f:
            m = LINE.search(line)
            if not m:
                continue
            key = (m.group(1).decode(), m.group(2).decode().lower())
            if key in wanted:
                out[key] = (int(m.group(3)), int(m.group(4)))
    return out


def main():
    idx = open(IDX, 'rb').read()
    wanted = []
    seen = set()
    for line in idx.decode('utf-8').splitlines():
        parts = line.split('|')
        if len(parts) < 6:
            continue
        key = (parts[1], parts[2].lower())
        if key not in seen:
            seen.add(key)
            wanted.append(key)
    then = sizes(sys.argv[1], seen)
    missing = [k for k in wanted if k not in then]
    print(len(wanted), 'textures in the season data;', len(then), 'found in', os.path.basename(sys.argv[1]), '-', len(missing), 'missing')
    if len(sys.argv) > 2:
        now = sizes(sys.argv[2], seen)
        changed = [k for k in wanted if k in then and now.get(k) != then[k]]
        print(len(changed), 'differ in', os.path.basename(sys.argv[2]) + ':')
        for k in changed:
            print('  ', k[0], k[1], then[k], '->', now.get(k))
    with open(OUT_TXT, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# The game\'s own sizes of the textures this data replaces, when it was made: group|path|stored size|size\n')
        for k in wanted:
            if k in then:
                f.write(f'{k[0]}|{k[1]}|{then[k][0]}|{then[k][1]}\n')
    with open(OUT_INC, 'w', encoding='utf-8', newline='\n') as f:
        f.write('// Made by tools/originals.py - do not edit. The game\'s own sizes of the textures the\n')
        f.write('// released season data (told by its seasons.idx) replaces, as they were when it was made.\n')
        f.write(f'static const uint64_t ORIGINALS_IDX_SIZE = {len(idx)}ull, ORIGINALS_IDX_HASH = 0x{fnv64(idx):016X}ull;\n')
        f.write('static const Original ORIGINALS[] = {\n')
        for k in wanted:
            if k in then:
                f.write(f'    {{ 0x{fnv64((k[0] + "|" + k[1]).encode()):016X}ull, {then[k][0]}u, {then[k][1]}u }},\n')
        f.write('};\n')
    print('written', OUT_TXT, 'and', OUT_INC)


if __name__ == '__main__':
    main()
