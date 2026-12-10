# Verification for archetype invariants-parity-and-monovariants
from itertools import product, combinations
from functools import lru_cache
from fractions import Fraction
from collections import deque
import random, math
import sympy as sp

def bfs(start, moves, target=None):
    dist = {start: 0}; q = deque([start])
    while q:
        s = q.popleft()
        if target is not None and s == target: return dist
        for t in moves(s):
            if t not in dist:
                dist[t] = dist[s] + 1; q.append(t)
    return dist

def tile_dominoes(cells):
    cells = set(cells)
    @lru_cache(None)
    def go(rem):
        if not rem: return True
        c = min(rem); r, k = c
        for d in [(r, k+1), (r+1, k)]:
            if d in rem and go(rem - frozenset([c, d])): return True
        return False
    return go(frozenset(cells))

def max_matching(cells):
    cells = set(cells)
    black = [c for c in cells if (c[0]+c[1]) % 2 == 0]
    match = {}
    def aug(u, seen):
        r, k = u
        for v in [(r+1,k),(r-1,k),(r,k+1),(r,k-1)]:
            if v in cells and v not in seen:
                seen.add(v)
                if v not in match or aug(match[v], seen):
                    match[v] = u; return True
        return False
    return sum(aug(b, set()) for b in black)

# ---------------- worked examples ----------------
# ex1: 1..20, replace a,b by a+b-1: random play always gives the same final number
finals = set()
for _ in range(200):
    L = list(range(1, 21))
    while len(L) > 1:
        a, b = random.sample(range(len(L)), 2)
        x, y = L[a], L[b]; L = [L[i] for i in range(len(L)) if i not in (a, b)] + [x+y-1]
    finals.add(L[0])
print("ex 1:", finals)
# ex2: |a-b| on 1..20: final parity (sum 210 even); 1 impossible; check smaller analogue exhaustively 1..8
@lru_cache(None)
def finals_absdiff(ms):
    if len(ms) == 1: return frozenset(ms)
    res = set()
    for i, j in combinations(range(len(ms)), 2):
        rest = [ms[k] for k in range(len(ms)) if k not in (i, j)] + [abs(ms[i]-ms[j])]
        res |= finals_absdiff(tuple(sorted(rest)))
    return frozenset(res)
print("ex 2: sum(1..20) parity", sum(range(1, 21)) % 2, "; 1..8 finals", sorted(finals_absdiff(tuple(range(1, 9)))))
# ex3: 5x5 minus one square: number of removable squares
board = [(r, c) for r in range(5) for c in range(5)]
ok = [s for s in board if tile_dominoes([c for c in board if c != s])]
print("ex 3:", len(ok), all((r+c) % 2 == 0 for r, c in ok))
# ex4: HHHHHTTTTT with HT->TH: min and max number of moves
def ht_moves(s):
    return [s[:i] + "TH" + s[i+2:] for i in range(len(s)-1) if s[i:i+2] == "HT"]
@lru_cache(None)
def ht_range(s):
    m = ht_moves(s)
    if not m: return (0, 0)
    rs = [ht_range(t) for t in m]
    return (1+min(r[0] for r in rs), 1+max(r[1] for r in rs))
print("ex 4:", ht_range("HHHHHTTTTT"))
# ex5: chameleons 10,14,21: can all become one colour?
def cham(s):
    out = []
    for i in range(3):
        j, k = [x for x in range(3) if x != i]
        if s[j] > 0 and s[k] > 0:
            t = list(s); t[j] -= 1; t[k] -= 1; t[i] += 2; out.append(tuple(t))
    return out
reach = bfs((10, 14, 21), cham)
print("ex 5:", any(sorted(t) == [0, 0, 45] for t in reach))

out = {}
# 1: 1..10, a,b -> a+b+2
L = list(range(1, 11))
while len(L) > 1:
    a, b = L.pop(random.randrange(len(L))), L.pop(random.randrange(len(L))); L.append(a+b+2)
out[1] = (L[0], sum(range(1, 11)) + 2*9)
# 2: 1..9 |a-b|, smallest final
out[2] = min(finals_absdiff(tuple(range(1, 10))))
# 3: chocolate 6x8: each break +1 piece
out[3] = 6*8 - 1
# 4: cut a piece into 4: pieces = 1 + 3k; smallest > 2024
out[4] = min(n for n in range(2025, 2100) if (n - 1) % 3 == 0)
# 5: 1..5, a,b -> ab+a+b
L = list(range(1, 6))
while len(L) > 1:
    a, b = L.pop(random.randrange(len(L))), L.pop(random.randrange(len(L))); L.append(a*b+a+b)
out[5] = L[0]
# 6: 9 coins heads, flip exactly 2: reach all tails?
def flip2(s):
    return [tuple(1-s[k] if k in (i, j) else s[k] for k in range(9)) for i, j in combinations(range(9), 2)]
out[6] = "Yes" if (0,)*9 in bfs((1,)*9, flip2) else "No"
# 7: from 1234, add 9 or permute digits; can reach 4000? (bounded search to 10^5, plus invariant)
def m7(n):
    res = [n+9] if n+9 < 100000 else []
    ds = str(n)
    for p in set(__import__("itertools").permutations(ds)):
        if p[0] != "0": res.append(int("".join(p)))
    return res
out[7] = ("Yes" if 4000 in bfs(1234, m7) else "No", 1234 % 9, 4000 % 9)
# 8: split pile of 50, score ab: random play
def split_score(n):
    piles = [n]; sc = 0
    while any(p > 1 for p in piles):
        i = random.choice([k for k, p in enumerate(piles) if p > 1]); p = piles.pop(i)
        a = random.randint(1, p-1); sc += a*(p-a); piles += [a, p-a]
    return sc
out[8] = {split_score(50) for _ in range(50)}
# 9: HTHTHTHTHT
out[9] = ht_range("HTHTHTHTHT")
# 10: knight tour a1 -> h8 impossible by colour: 63 moves from a dark square ends on light
out[10] = "No" if ((0+0) % 2 == (7+7) % 2 and 63 % 2 == 1) else "?"
# 11: knight min moves (0,0)->(1,0) on infinite board
K = [(1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)]
def km(s):
    return [(s[0]+a, s[1]+b) for a, b in K if abs(s[0]+a) < 8 and abs(s[1]+b) < 8]
out[11] = bfs((0, 0), km, (1, 0))[(1, 0)]
# 12: subtractive Euclid on (391,255)
a, b = 391, 255
while a != b:
    if a > b: a -= b
    else: b -= a
out[12] = (a, math.gcd(391, 255))
# 13: 10x10 minus opposite corners, max dominoes
cells = [(r, c) for r in range(10) for c in range(10) if (r, c) not in [(0, 0), (9, 9)]]
out[13] = max_matching(cells)
# 14: 10 coins heads, flip exactly 4 per move, min moves to all tails (state = #heads)
def f4(h):
    return [h - k + (4 - k) for k in range(5) if k <= h and 4 - k <= 10 - h]
out[14] = bfs(10, f4, 0)[0]
# 15: frog +-3, +-5, 10 jumps: distinct positions
out[15] = len({sum(p) for p in product([3, -3, 5, -5], repeat=10)})
# 16: 5 lamps in circle, toggle adjacent pair
def lamp(s):
    return [tuple(1-s[k] if k in (i, (i+1) % 5) else s[k] for k in range(5)) for i in range(5)]
out[16] = len(bfs((0,)*5, lamp))
# 17: 4 red, 6 green, 9 blue; which monochrome endings
reach = bfs((4, 6, 9), cham)
out[17] = [["red", "green", "blue"][i] for i in range(3) if tuple(19 if k == i else 0 for k in range(3)) in reach]
# 18: 3x3 signs, flip row/col; one corner minus -> all plus?
def rc(s):
    res = []
    for r in range(3):
        res.append(tuple(1-s[k] if k//3 == r else s[k] for k in range(9)))
    for c in range(3):
        res.append(tuple(1-s[k] if k % 3 == c else s[k] for k in range(9)))
    return res
start = tuple(1 if k == 0 else 0 for k in range(9))
out[18] = "Yes" if (0,)*9 in bfs(start, rc) else "No"
# 19: rotation move preserves sum of squares: 50 vs 51
a, b = sp.symbols('a b')
assert sp.simplify(((a+b)/sp.sqrt(2))**2 + ((a-b)/sp.sqrt(2))**2 - a**2 - b**2) == 0
out[19] = "No" if 3**2+4**2+5**2 != 1+1+49 else "?"
# 20: hexagon 1,0,1,0,0,0, add 1 to two adjacent; alternating sum invariant
alt = lambda s: sum(((-1)**i) * s[i] for i in range(6))
for i in range(6):
    v = [0]*6; v[i] += 1; v[(i+1) % 6] += 1; assert alt(v) == 0
out[20] = "No" if alt([1,0,1,0,0,0]) != 0 else "?"
# 21: (1,1) -> (a+b,b) or (a,a+b): reach (12,18)? fewest moves to (21,13)
def pm(s):
    a, b = s; return [t for t in [(a+b, b), (a, a+b)] if max(t) <= 40]
d = bfs((1, 1), pm)
out[21] = ((12, 18) in d, d.get((21, 13)))
# 22: 1..6, a,b -> ab/(a+b)
L = [Fraction(k) for k in range(1, 7)]
while len(L) > 1:
    a, b = L.pop(random.randrange(len(L))), L.pop(random.randrange(len(L))); L.append(a*b/(a+b))
out[22] = L[0]
# 23: 1000: halve if even, subtract 1 if odd, moves to 0
n, c = 1000, 0
while n:
    n = n//2 if n % 2 == 0 else n-1; c += 1
out[23] = c
# 24: 8x8 minus corner tiled by 1x3 trominoes?
def tile_trom(cells):
    @lru_cache(None)
    def go(rem):
        if not rem: return True
        c = min(rem); r, k = c
        for sh in [[(r, k), (r, k+1), (r, k+2)], [(r, k), (r+1, k), (r+2, k)]]:
            if all(x in rem for x in sh) and go(rem - frozenset(sh)): return True
        return False
    return go(frozenset(cells))
out[24] = "Yes" if tile_trom([(r, c) for r in range(8) for c in range(8) if (r, c) != (0, 0)]) else "No"
# 25: 4x4 coins, flip a 2x2 block: reachable patterns
blocks = [[(r, c), (r+1, c), (r, c+1), (r+1, c+1)] for r in range(3) for c in range(3)]
def b22(s):
    return [tuple(1-s[k] if (k//4, k % 4) in B else s[k] for k in range(16)) for B in blocks]
out[25] = len(bfs((0,)*16, b22))
# 26: 4 tokens on squares 1-4 of a 12-square row, slide right one onto empty: min/max moves
@lru_cache(None)
def slide(s):
    m = [tuple(sorted(s[:i] + (s[i]+1,) + s[i+1:])) for i in range(4) if s[i] < 12 and s[i]+1 not in s]
    if not m: return (0, 0)
    rs = [slide(t) for t in m]
    return (1+min(r[0] for r in rs), 1+max(r[1] for r in rs))
out[26] = slide((1, 2, 3, 4))
# 27: 4x4 by T-tetrominoes?
T = []
base = [[(0,0),(0,1),(0,2),(1,1)],[(1,0),(1,1),(1,2),(0,1)],[(0,0),(1,0),(2,0),(1,1)],[(0,1),(1,1),(2,1),(1,0)]]
def tile_T(cells):
    @lru_cache(None)
    def go(rem):
        if not rem: return True
        c = min(rem)
        for sh in base:
            for anchor in sh:
                pl = [(c[0]+x-anchor[0], c[1]+y-anchor[1]) for x, y in sh]
                if all(p in rem for p in pl) and go(rem - frozenset(pl)): return True
        return False
    return go(frozenset(cells))
out[27] = "Yes" if tile_T([(r, c) for r in range(4) for c in range(4)]) else "No"
# 28: any 5 integers contain two with even sum (check all parity patterns)
out[28] = "Yes" if all(any((p[i]+p[j]) % 2 == 0 for i, j in combinations(range(5), 2)) for p in product([0, 1], repeat=5)) else "No"
# 29: 3x3 grid 1..9, add or subtract 1 at two adjacent cells, common value
adj = [(i, j) for i, j in combinations(range(9), 2) if abs(i//3-j//3)+abs(i % 3-j % 3) == 1]
M = sp.Matrix([[1 if k in e else 0 for e in adj] for k in range(9)])
cands = []
for kval in range(-20, 30):
    target = sp.Matrix([kval - (k+1) for k in range(9)])
    # integer solvability: bipartite connected graph -> need black sum == white sum; verify with explicit spanning-tree solve
    black = [k for k in range(9) if (k//3 + k % 3) % 2 == 0]
    if sum(target[k] for k in black) == sum(target[k] for k in range(9) if k not in black):
        cands.append(kval)
# explicit integer solution for k=5 via tree peeling (leaf elimination on a spanning tree)
tree = [(0,1),(1,2),(0,3),(3,6),(6,7),(7,8),(4,5),(1,4)]  # spanning tree of grid
x = {e: 0 for e in tree}; r = [5 - (k+1) for k in range(9)]
remaining = list(tree)
while remaining:
    degs = {}
    for e in remaining:
        for v in e: degs[v] = degs.get(v, 0) + 1
    e = next(e for e in remaining if degs[e[0]] == 1 or degs[e[1]] == 1)
    leaf = e[0] if degs[e[0]] == 1 else e[1]; other = e[1] if leaf == e[0] else e[0]
    x[e] = r[leaf]; r[leaf] -= x[e]; r[other] -= x[e]; remaining.remove(e)
assert all(v == 0 for v in r)
out[29] = cands
# 30: 100 tokens in box 1, two tokens in box i -> one in box i+1; moves and final
boxes = [100] + [0]*10; moves = 0
while any(b >= 2 for b in boxes):
    i = random.choice([k for k, b in enumerate(boxes) if b >= 2])
    boxes[i] -= 2; boxes[i+1] += 1; moves += 1
out[30] = (moves, [k+1 for k, b in enumerate(boxes) if b], sum(boxes))
for k in range(1, 31):
    print(f"iso {k}: {out[k]}")
