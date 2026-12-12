#!/usr/bin/env python3
"""The game's own romfs files, for Setup's check: romfs_files.py <extracted v1.0.2 romfs> > runtime/romfs_files.h

Names, sizes and checksums only (the first 8 bytes of each file's SHA-256); nothing of the files themselves.
"""
import hashlib
import os
import sys


def main():
    if len(sys.argv) != 2 or not os.path.isdir(os.path.join(sys.argv[1], 'Archive')):
        sys.exit(__doc__)
    root = sys.argv[1]
    rows = []
    for d, _, names in os.walk(root):
        for n in names:
            p = os.path.join(d, n)
            h = hashlib.sha256()
            with open(p, 'rb') as f:
                while b := f.read(1 << 20):
                    h.update(b)
            rows.append((os.path.relpath(p, root).replace(os.sep, '/'), os.path.getsize(p), h.hexdigest()[:16]))
    out = ['// Super Mario Bros. 35 v1.0.2\'s game data: its romfs files, their sizes and checksums (the first 8 bytes of each',
           '// one\'s SHA-256). Generated from an extracted romfs by tools/romfs_files.py; runtime/romfs_build.c checks a romfs',
           '// folder against it.',
           '#pragma once',
           '',
           'static const struct { const char *path; unsigned long long size, sha; } k_romfs_files[] = {']
    out += [f'    {{"{p}", {size}ull, 0x{sha}ull}},' for p, size, sha in sorted(rows)]
    out += ['};', '']
    sys.stdout.buffer.write('\n'.join(out).encode())


if __name__ == '__main__':
    main()
