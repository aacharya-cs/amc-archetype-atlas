import re, sys

def read_arg(s, i):
    """Read one LaTeX argument starting at i. Returns (text, next_i) or None."""
    while i < len(s) and s[i] in ' \t\n':
        i += 1
    if i >= len(s):
        return None
    if s[i] == '{':
        depth = 0
        j = i
        while j < len(s):
            if s[j] == '{' and (j == 0 or s[j-1] != '\\'): depth += 1
            elif s[j] == '}' and s[j-1] != '\\':
                depth -= 1
                if depth == 0:
                    return s[i+1:j], j+1
            j += 1
        return None                       # unbalanced: refuse
    if s[i] == '\\':                      # control word, e.g. \alpha
        m = re.match(r'\\[a-zA-Z]+', s[i:])
        if m: return m.group(0), i + m.end()
        return s[i:i+2], i+2              # control symbol
    return s[i], i+1                      # single character

def normalize(s, cmd, nargs):
    out = []
    i = 0
    pat = re.compile(r'\\' + cmd + r'(?![a-zA-Z])')
    changed = 0
    while True:
        m = pat.search(s, i)
        if not m:
            out.append(s[i:]); break
        out.append(s[i:m.start()])
        j = m.end()
        # \sqrt may carry an optional [n]
        opt = ''
        if cmd == 'sqrt':
            k = j
            while k < len(s) and s[k] in ' \t\n': k += 1
            if k < len(s) and s[k] == '[':
                e = s.index(']', k)
                opt = s[k:e+1]; j = e+1
        args = []
        jj = j
        ok = True
        for _ in range(nargs):
            r = read_arg(s, jj)
            if r is None: ok = False; break
            args.append(r[0]); jj = r[1]
        if not ok:
            out.append(s[m.start():j]); i = j; continue
        args = [normalize(a, cmd, nargs)[0] for a in args]   # recurse: nested calls live inside args
        new = '\\' + cmd + opt + ''.join('{'+a+'}' for a in args)
        old = s[m.start():jj]
        if new != old: changed += 1
        out.append(new)
        i = jj
    return ''.join(out), changed

if __name__ == '__main__':
    FILES = ['00-front.md','01-counting.md','01-number-theory.md','02-algebra.md',
             '03-geometry.md','04-trigonometry.md','05-complex.md']
    total = 0
    for f in FILES:
        s = open(f).read()
        per = {}
        for cmd, n in [('binom',2), ('frac',2), ('dfrac',2), ('tfrac',2), ('sqrt',1)]:
            s, c = normalize(s, cmd, n)
            if c: per[cmd] = c
        open(f,'w').write(s)
        if per:
            print(f"  {f:22} " + ", ".join(f"{k}:{v}" for k,v in per.items()))
            total += sum(per.values())
    print(f"\n  normalized {total} call sites to fully-braced form")
