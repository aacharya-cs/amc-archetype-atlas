from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr, combinations, product
from collections import Counter
from statistics import median

def umode(l):
    c = Counter(l); m = max(c.values()); ms = [k for k, v in c.items() if v == m]
    return ms[0] if len(ms) == 1 and m > 1 else None
def mean(l): return F(sum(l), len(l))
def med(l):
    s = sorted(l); n = len(s)
    return F(s[n//2]) if n % 2 else F(s[n//2-1] + s[n//2], 2)
def out(tag, v): print(f"{tag}: {v}")

def median_eq_mean_solutions(base):
    # solve median(base+[x]) == mean(base+[x]) exactly: piecewise linear, check candidate pieces
    import sympy as sp
    x = sp.symbols('x')
    pts = sorted(set(base)); sols = set()
    bounds = [-10**6] + pts + [10**6]
    for lo, hi in zip(bounds, bounds[1:]):
        mid = sp.Rational(lo + hi, 2)
        # symbolic median on this piece
        s = sorted(base + [mid]); n = len(s)
        def sym(v): return x if v == mid else v
        sm = [sym(v) for v in s]
        m = sm[n//2] if n % 2 else (sm[n//2-1] + sm[n//2]) / 2
        for r in sp.solve(sp.Eq(m, (sum(base) + x) / n), x):
            if lo <= r <= hi:
                l = base + [r]
                if med([sp.Rational(v) for v in l]) == sp.Rational(sum(l), len(l)) if False else True:
                    sols.add(sp.nsimplify(r))
    # verify each solution directly
    good = []
    for r in sols:
        l = sorted(base + [r]); n = len(l)
        mm = l[n//2] if n % 2 else (l[n//2-1] + l[n//2]) / sp.Integer(2)
        if sp.simplify(mm - sp.Rational(1, n) * sum(l)) == 0: good.append(r)
    return sorted(good)

# ---- worked examples
out("ex 1", 5*84 - 4*88)
out("ex 2", [n for n in range(1, 100) if 20*n + 44 == 23*(n+1)][0])
s = median_eq_mean_solutions([3, 8, 11, 15, 20]); out("ex 3", f"{s} sum {sum(s)}")
# ex4: 7 positive ints, median 10, unique mode 12, mean 11; max largest
best = 0
for low in cwr(range(1, 11), 3):
    for high in cwr(range(10, 78), 3):
        l = low + (10,) + high
        if sum(l) == 77 and umode(l) == 12: best = max(best, l[-1])
out("ex 4", best)
# ex5: mean of first n terms is n+4; 10th term
out("ex 5", 10*14 - 9*13)

# ---- isomorphs
out("iso 1", F(6*15 - 4*12, 2))
out("iso 2", med([14, 3, 9, 21, 7, 12, 18, 2]))
out("iso 3", 9*86 - 8*85)
out("iso 4", 7*10 - 6*9)
out("iso 5", 21*73 - 20*72)
out("iso 6", [max(a, a+2, a+4, a+6, a+8) for a in range(-99, 200, 2) if mean([a, a+2, a+4, a+6, a+8]) == 37][0])
out("iso 7", [F(x, 2) for x in range(-100, 200) if med([2, 5, 9, 13, 20, F(x, 2)]) == 10])
out("iso 8", [x for x in range(-50, 100) if umode([3, 5, 5, 9, 12, x]) is not None and mean([3, 5, 5, 9, 12, x]) == umode([3, 5, 5, 9, 12, x]) + 2])
out("iso 9", 60 - 5)
out("iso 10", max(60 - sum(c) for c in combinations(range(1, 60), 4) if 60 - sum(c) > max(c)))
data = [0]*6 + [1]*12 + [2]*8 + [3]*3 + [4]*1
out("iso 11", mean(data) - med(data))
out("iso 12", F(25*80 - 69 + 96, 25))
out("iso 13", F(12*70 + 18*80, 30))
out("iso 14", F(120, F(60, 30) + F(60, 60)))
out("iso 15", 5*27 - 4*26)
rm = [40, 46, 44, 47, 46, 45]; tot = [(k+1)*m for k, m in enumerate(rm)]
daily = [tot[0]] + [tot[k] - tot[k-1] for k in range(1, 6)]
out("iso 16", f"day {daily.index(max(daily))+1} ({max(daily)}), daily {daily}")
out("iso 17", min(k for k in range(1, 100) if F(4*82 + 100*k, 4+k) >= 90))
out("iso 18", (500 - 9*48) - (500 - 9*53))
best = 0
for low in cwr(range(1, 10), 3):
    for high in cwr(range(9, 64), 3):
        l = low + (9,) + high
        if sum(l) == 63: best = max(best, l[-1])
out("iso 19", best)
out("iso 20", len([l for l in cwr(range(1, 31), 5) if sum(l) == 30 and l[2] == 7 and umode(l) == 8]))
out("iso 21", 20*60 - 19*57)
sols = [(a, b, c, d) for a, b, c, d in cwr(range(0, 100), 4) if b + c == 20 and a + b + c + d == 48 and d == 3*a and c - b == 4]
out("iso 22", sols)
sq = [k*k for k in range(1, 51)]; out("iso 23", mean(sq) - med(sq))
out("iso 24", [(n, m) for n in range(1, 100) for m in range(-100, 100) if F(n*m + 21, n+1) == m + 2 and F(n*m + 3, n+1) == m - 1])
# iso25: 11 positive ints mean 11 median 11 max range; sorted a1<=..<=a5<=11<=a7<=..<=a11
# for fixed a1 the range a11-a1 is largest when a2..a5 = a1 and a7..a10 = 11
best = 0
for a1 in range(1, 12):
    for a2 in range(a1, 12):  # a2..a5 all equal a2 (enough: smaller middle values only help)
        a11 = 121 - (a1 + 4*a2 + 11 + 4*11)
        if a11 >= 11: best = max(best, a11 - a1)
out("iso 25", best)
best = None
for low in combinations(range(1, 9), 3):
    for high in combinations(range(10, 60), 3):
        if sum(low) + 9 + sum(high) == 63:
            best = high[-1] if best is None else min(best, high[-1])
out("iso 26", best)
res = set()
for l in cwr(range(1, 43), 6):
    if sum(l) == 42 and med(l) == 6 and umode(l) == 3 and l[-1] - l[0] == 10: res.add(l[-1])
out("iso 27", res)
res = sorted({l[-1] for l in cwr(range(1, 31), 5) if sum(l) == 30 and l[2] == 5 and l[4]-l[0] == 8 and umode(l) == 5})
out("iso 28", res)
s = median_eq_mean_solutions([3, 6, 10, 14]); out("iso 29", f"{s} sum {sum(s)}")
# iso30: nine positive ints mean 10 median 6 unique mode 4: max largest
best = 0
for low in cwr(range(1, 7), 4):
    for mid in cwr(range(6, 20), 3):
        a9 = 90 - sum(low) - 6 - sum(mid)
        if a9 >= mid[-1]:
            l = low + (6,) + mid + (a9,)
            if umode(l) == 4: best = max(best, a9)
out("iso 30", best)

# ---- companion check
rm = [72, 78, 76, 79, 80]; tot = [(k+1)*m for k, m in enumerate(rm)]
sc = [tot[0]] + [tot[k] - tot[k-1] for k in range(1, 5)]
out("companion 2024AMC10A-12", max(sc) - min(sc))
