#!/usr/bin/env python3
"""Merge past-AMC classifications and model problems into the chapters.

Usage:
    python3 tools/amc_integrate.py data/amc-classification.json [--python PATH]

The input holds, per contest paper, an archetype label for every problem and a set of
ORIGINAL companion problems for the matched ones (each with a verification script):

    {"papers": [{"paper": "2024AMC10A",
                 "problems": [{"n": 14, "archetype": "<key>|null", "confidence": "high|medium|low", ...}],
                 "models":   [{"source": 14, "archetype": "<key>", "question": "...",
                               "answer": "...", "note": "...", "check": "<python>"}]}]}

For every archetype it writes, between %<amc-generated> markers (so re-running replaces
rather than duplicates):
  * a `seenontheamc` line under the trigger, citing (never quoting) the contest problems;
  * the companion problems, as a resumed `isomorphs` list under \\modelledhead;
  * their answers in the answer key, each naming the contest problem it accompanies.
Models marked "dropped" (with a reason) are skipped.
With --python, every verification script is re-run first; a failure aborts the merge.
"""
import json, re, subprocess, sys, os, argparse

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CHAPTERS = ['counting', 'number-theory', 'algebra', 'geometry', 'trigonometry', 'complex']
BEGIN, END = '%<amc-generated>', '%</amc-generated>'

def paper_parts(paper):                       # '2024AMC10A' -> ('2024', '10A')
    m = re.fullmatch(r'(\d{4})AMC(\d{2}[AB])', paper)
    return m.group(1), m.group(2)

def cite(paper, n):
    y, c = paper_parts(paper)
    return f'\\amcref{{{y}}}{{{c}}}{{{n}}}'

def strip_generated(t):
    return re.sub(r'\n?' + re.escape(BEGIN) + r'.*?' + re.escape(END) + r'\n?', '\n', t, flags=re.S)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('data')
    ap.add_argument('--python', help='interpreter (with sympy) to re-run verification scripts')
    a = ap.parse_args()
    papers = json.load(open(a.data))['papers']
    order = {p['paper']: i for i, p in enumerate(sorted(papers, key=lambda p: p['paper']))}

    cites, models = {}, {}
    for p in papers:
        for q in p['problems']:
            if q.get('archetype') and q.get('confidence') in ('high', 'medium'):
                cites.setdefault(q['archetype'], []).append((order[p['paper']], q['n'], p['paper']))
        for m in p.get('models', []):
            if m.get('dropped'):
                continue
            models.setdefault(m['archetype'], []).append((order[p['paper']], m['source'], p['paper'], m))

    if a.python:
        bad = 0
        for lst in models.values():
            for _, _, paper, m in lst:
                r = subprocess.run([a.python, '-c', m['check']], capture_output=True, text=True, timeout=300)
                out = r.stdout.strip()
                if r.returncode or out != str(m.get('check_output', '')).strip():
                    bad += 1
                    print(f'CHECK FAILED {paper} #{m["source"]}: got {out!r} want {m.get("check_output")!r} {r.stderr[-200:]}')
        if bad:
            sys.exit(f'{bad} verification scripts failed; nothing written')
        print('all verification scripts reproduce their recorded output')

    seen_keys = set()
    for ch in CHAPTERS:
        path = os.path.join(ROOT, 'chapters', ch + '.tex')
        t = strip_generated(open(path).read())
        keys = re.findall(r'\\archetype\{([^}]*)\}', t)
        for key in keys:
            seen_keys.add(key)
            c = sorted(cites.get(key, []))
            ms = sorted(models.get(key, []), key=lambda x: (x[0], x[1]))
            if not c and not ms:
                continue
            start = t.index(f'\\archetype{{{key}}}')
            nxt = re.search(r'\\archetype\{|\\beyondtheamc|\\begin\{answerkey\}', t[start + 1:])
            end = start + 1 + nxt.start()
            block = t[start:end]
            if c:
                line = ', '.join(cite(pp, n) for _, n, pp in c) + '.'
                block = block.replace('\\end{trigger}\n',
                    f'\\end{{trigger}}\n{BEGIN}\n\\begin{{seenontheamc}}\n{line}\n\\end{{seenontheamc}}\n{END}\n', 1)
            n0 = 0
            if ms:
                iso = re.search(r'\\begin\{isomorphs\}(.*?)\\end\{isomorphs\}', block, re.S)
                n0 = len(re.findall(r'^\\item\b', iso.group(1), re.M))
                items = '\n'.join(f'\\item {m["question"].strip()}' for *_, m in ms)
                block = (block[:iso.end()] + f'\n{BEGIN}\n\\modelledhead\n\\begin{{isomorphs}}[resume]\n'
                         f'{items}\n\\end{{isomorphs}}\n{END}' + block[iso.end():])
            t = t[:start] + block + t[end:]
            if ms:
                m_ans = re.search(r'\\begin\{answerset\}\{' + re.escape(key) + r'\}(.*?)\\end\{answerset\}', t, re.S)
                lines = []
                for i, (_, n, pp, m) in enumerate(ms, start=n0 + 1):
                    note = m.get('note', '').strip().rstrip('.')
                    note = (note + '; ' if note else '') + 'companion to ' + cite(pp, n)
                    lines.append(f'\\ans{{{i}}} ${m["answer"].strip()}$ --- {note}.')
                ins = f'{BEGIN}\n' + '\n'.join(lines) + f'\n{END}\n'
                t = t[:m_ans.end() - len('\\end{answerset}')] + ins + t[m_ans.end() - len('\\end{answerset}'):]
        open(path, 'w').write(re.sub(r'\n{3,}', '\n\n', t))

    unknown = (set(cites) | set(models)) - seen_keys
    if unknown:
        sys.exit(f'unknown archetype keys: {unknown}')
    nc = sum(len(v) for v in cites.values()); nm = sum(len(v) for v in models.values())
    print(f'{nc} citations across {len(cites)} archetypes; {nm} model problems across {len(models)} archetypes')

if __name__ == '__main__':
    main()
