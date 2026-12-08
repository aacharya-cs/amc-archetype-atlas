#!/usr/bin/env python3
"""Pre-flight fixes. NOTE: must NOT touch the YAML front matter block."""
import sys, re
for p in sys.argv[1:]:
    lines = open(p).read().split('\n')
    # find YAML block extent (only if file STARTS with ---)
    yaml_end = -1
    if lines and lines[0].strip() == '---':
        for i in range(1, len(lines)):
            if lines[i].strip() == '---':
                yaml_end = i; break
    out = []
    for i, l in enumerate(lines):
        out.append(l)
        if i <= yaml_end:            # never inject inside/at the YAML header
            continue
        if l.strip() == '---' and i+1 < len(lines) and lines[i+1].strip() != '':
            out.append('')
    s = '\n'.join(out).replace('&nbsp;', '~')
    open(p, 'w').write(s)
    bare = len(re.findall(r'(?<!\\)&', s))
    print(f'  {p:22} yaml_ends_line={yaml_end:3}  bare_&={bare}')
