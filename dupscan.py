#!/usr/bin/env python3
"""Internal duplicate detector for the AMC Archetype Atlas.

Flags within-archetype problem pairs that are TRUE duplicates: identical
question, OR same answer + same number-multiset + high token overlap. Mere
variations (same setup, different question/answer) are NOT flagged.

Usage:  python3 dupscan.py            # scans the six chapter .md files in CWD
"""
import re, sys
from itertools import combinations

FILES = ['01-counting.md', '01-number-theory.md', '02-algebra.md',
         '03-geometry.md', '04-trigonometry.md', '05-complex.md']

def qnorm(s):
    s = s.lower()
    s = s.replace(r'\dfrac', r'\frac').replace(r'\tfrac', r'\frac')
    s = s.replace(r'\operatorname', r'\mathrm').replace(r'\triangle', '').replace(r'\displaystyle', '')
    s = re.sub(r'\\left|\\right|\\,|\\!|\\;|\$|\\ ', '', s)
    return re.sub(r'[^a-z0-9\\{}^_+=/.-]', '', s)

def anorm(a):
    a = a.lower().replace(r'\dfrac', r'\frac').replace(r'\tfrac', r'\frac')
    a = re.sub(r'\\left|\\right|\\,|\\!|\$|\s', '', a)
    return re.sub(r'[^a-z0-9\\{}^_+=/.,:-]', '', a)

def toks(s): return set(re.findall(r'[a-z]+|\d+', s.lower()))
def nums(s): return tuple(sorted(re.findall(r'\d+', s)))
def jac(a, b):
    A, B = toks(a), toks(b)
    return len(A & B) / len(A | B) if A and B else 0

def main():
    data = {}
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
            qd = {int(n): re.sub(r'\s+', ' ', t).strip() for n, t in items}
            km = re.search(r'\*\*' + re.escape(name) + r'\.\*\*(.*?)(?=\n\n|\Z)', s, re.S)
            ans = {}
            if km:
                for n, a in re.findall(r'\((\d+)\)\s*(.*?)(?=\s*\(\d+\)|\Z)', km.group(1), re.S):
                    ans[int(n)] = a.strip().rstrip('.')
            data[(f, name)] = {n: (qd[n], ans.get(n, '')) for n in qd}

    dups = []
    for key, items in data.items():
        for n1, n2 in combinations(sorted(items), 2):
            q1, a1 = items[n1]; q2, a2 = items[n2]
            same_ans = anorm(a1) == anorm(a2) and anorm(a1) != ''
            same_q = qnorm(q1) == qnorm(q2)
            if same_q or (same_ans and nums(q1) == nums(q2) and jac(q1, q2) >= 0.7):
                dups.append((key[1], n1, n2, same_q, same_ans, q1, q2, a1, a2))

    total = sum(len(v) for v in data.values())
    print(f"scanned {total} isomorphs across {len(data)} archetypes")
    print(f"TRUE duplicate pairs: {len(dups)}\n")
    for name, n1, n2, sq, sa, q1, q2, a1, a2 in dups:
        print(f"[{name}] #{n1} vs #{n2}  {'Q=' if sq else ''}{'A=' if sa else ''}")
        print(f"    {n1}: {q1[:80]}  => {a1[:28]}")
        print(f"    {n2}: {q2[:80]}  => {a2[:28]}")
    print("\nNote: 'Same cubic: find ...' pairs may be false positives — the phrase")
    print("refers to different preceding problems; check that their answers differ.")
    return 1 if dups else 0

if __name__ == '__main__':
    sys.exit(main())
