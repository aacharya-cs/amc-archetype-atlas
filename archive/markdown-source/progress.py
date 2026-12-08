import sys, re
s = open(sys.argv[1]).read()
ge, mis, tot = 0, 0, 0
names=[]
for sec in re.split(r'\n## ', s):
    if r'\begin{trigger}' not in sec: continue
    name = sec.split('\n')[0].strip()
    m = re.search(r'### Isomorphs(.*?)(?=\n\*\*Confusable)', sec, re.S)
    if not m: continue
    iso = re.findall(r'^\s*(\d+)\.', m.group(1), re.M)
    n = len(iso); tot += n
    if n >= 30: ge += 1
    names.append((name, n))
print(f"  at 30+: {ge}/{len(names)} | total isomorphs: {tot}")
for nm,n in names:
    if n < 30: print(f"    short: {nm} ({n})")
