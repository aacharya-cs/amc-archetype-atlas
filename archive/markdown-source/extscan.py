#!/usr/bin/env python3
"""External collision scanner for the AMC Archetype Atlas.

Shingles a supplied AMC corpus PDF and flags any new problem (the last 5
isomorphs of each archetype, i.e. the most recent additions) that shares a long
verbatim token run with the corpus. Short runs (<= ~7 tokens) are almost always
shared boilerplate phrasing ("inscribed in a circle of radius"); a true
reproduction shows runs of 10+ tokens carrying the specific numbers.

The corpus PDF is copyrighted and is NOT shipped with this project — supply your
own copy. Requires `pdftotext` (poppler-utils).

Usage:  python3 extscan.py /path/to/amc-corpus.pdf  [K]
        K = minimum shared run length to flag (default 6)
"""
import re, sys, subprocess, tempfile, os

FILES = ['01-counting.md', '01-number-theory.md', '02-algebra.md',
         '03-geometry.md', '04-trigonometry.md', '05-complex.md']

def toks(s):
    s = s.lower()
    s = re.sub(r'\\[a-z]+', ' ', s)       # drop LaTeX commands
    s = re.sub(r'[^a-z0-9 ]', ' ', s)
    return [w for w in s.split() if w]

def main():
    if len(sys.argv) < 2:
        print(__doc__); return 2
    corpus_pdf = sys.argv[1]
    K = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    if not os.path.exists(corpus_pdf):
        print(f"corpus PDF not found: {corpus_pdf}"); return 2

    with tempfile.NamedTemporaryFile(suffix='.txt', delete=False) as tf:
        txt = tf.name
    subprocess.run(['pdftotext', corpus_pdf, txt], check=True)
    ctok = toks(open(txt).read())
    os.unlink(txt)

    cgrams = {L: set() for L in range(K, 13)}
    for L in cgrams:
        for i in range(len(ctok) - L + 1):
            cgrams[L].add(tuple(ctok[i:i + L]))
    print(f"corpus tokens: {len(ctok)}  (min run flagged: {K})")

    new = []
    for f in FILES:
        s = open(f).read()
        for sec in re.split(r'\n## ', s):
            if r'\begin{trigger}' not in sec:
                continue
            name = sec.split('\n')[0].strip()
            m = re.search(r'### Isomorphs(.*?)(?=\n\*\*Confusable)', sec, re.S)
            if not m:
                continue
            items = re.findall(r'^\s*(\d+)\.\s*(.*?)(?=\n\s*\d+\.|\Z)', m.group(1), re.S | re.M)
            items = [(int(n), re.sub(r'\s+', ' ', t).strip()) for n, t in items]
            for n, t in sorted(items)[-5:]:     # the 5 most recent additions
                new.append((name, n, t))
    print(f"new problems checked: {len(new)}\n")

    def longest_run(pt):
        best, seq = 0, None
        for i in range(len(pt)):
            for j in range(i + best + 1, len(pt) + 1):
                L = j - i
                if L in cgrams and tuple(pt[i:j]) in cgrams[L] and L > best:
                    best, seq = L, pt[i:j]
        return best, seq

    flagged = []
    kset = cgrams[K]
    for name, n, t in new:
        pt = toks(t)
        if any(tuple(pt[i:i + K]) in kset for i in range(len(pt) - K + 1)):
            b, seq = longest_run(pt)
            flagged.append((b, name, n, t, ' '.join(seq) if seq else ''))
    flagged.sort(reverse=True)
    print(f"problems with a {K}+ token verbatim run: {len(flagged)}\n")
    for b, name, n, t, seq in flagged:
        print(f"[{name[:34]}] #{n}  run={b}")
        print(f"    Q: {t[:90]}")
        print(f'    match: "{seq}"')
    print("\nReview runs >= ~10 tokens that also carry specific numbers — those are")
    print("potential reproductions. Shorter runs are shared phrasing, not collisions.")
    return 0

if __name__ == '__main__':
    sys.exit(main())
