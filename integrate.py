import sys, json, re

def integrate(bankfile, mdfile):
    bank = json.load(open(bankfile))
    s = open(mdfile).read()
    report = []
    for name, probs in bank.items():
        # ---- locate the archetype section ----
        secpat = re.compile(r'(\n## ' + re.escape(name) + r'\n.*?)(?=\n## |\Z)', re.S)
        m = secpat.search(s)
        if not m:
            raise ValueError(f"section not found: {name}")
        sec = m.group(1)
        # ---- isomorphs: find last number, append ----
        iso = re.search(r'(### Isomorphs\n)(.*?)(\n\*\*Confusable)', sec, re.S)
        if not iso:
            raise ValueError(f"isomorphs block not found: {name}")
        body = iso.group(2)
        nums = [int(x) for x in re.findall(r'^\s*(\d+)\.', body, re.M)]
        N = max(nums)
        add_lines = "".join(f"\n{N+i+1}. {q}" for i,(q,a,note) in enumerate(probs))
        # ensure the new lines go right after the last isomorph line
        new_body = body.rstrip('\n') + add_lines + '\n'
        new_sec = sec[:iso.start(2)] + new_body + sec[iso.end(2):]
        s = s[:m.start(1)] + new_sec + s[m.end(1):]
        # ---- answer key: find paragraph, append entries ----
        keypat = re.compile(r'(\*\*' + re.escape(name) + r'\.\*\*.*?)(?=\n\n|\Z)', re.S)
        km = keypat.search(s)
        if not km:
            raise ValueError(f"answer-key entry not found: {name}")
        entry = km.group(1).rstrip()
        addk = ""
        for i,(q,a,note) in enumerate(probs):
            n = N+i+1
            note = (note or "").strip().rstrip('.')
            a_fmt = a if "$" in a else f"${a}$"
            addk += f" ({n}) {a_fmt}" + (f" --- {note}." if note else ".")
        s = s[:km.start(1)] + entry + addk + s[km.end(1):]
        report.append(f"  {name}: {N} -> {N+len(probs)}")
    open(mdfile,'w').write(s)
    print("\n".join(report))

if __name__ == "__main__":
    integrate(sys.argv[1], sys.argv[2])
