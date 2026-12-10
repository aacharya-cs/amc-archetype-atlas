"""Checks for archetype spatial-visualization-nets-and-unit-cubes.
Every answer is recomputed by brute force on explicit unit-cube models."""
from fractions import Fraction as Fr
from itertools import product, combinations
from math import gcd, floor


def painted_box(a, b, c, painted=None):
    """painted: set of faces among 'x0','x1','y0','y1','z0','z1' (default all).
    Returns dict k -> number of unit cubes with exactly k painted faces."""
    if painted is None:
        painted = {'x0', 'x1', 'y0', 'y1', 'z0', 'z1'}
    cnt = {}
    for i, j, k in product(range(a), range(b), range(c)):
        p = 0
        p += ('x0' in painted and i == 0) + ('x1' in painted and i == a - 1)
        p += ('y0' in painted and j == 0) + ('y1' in painted and j == b - 1)
        p += ('z0' in painted and k == 0) + ('z1' in painted and k == c - 1)
        cnt[p] = cnt.get(p, 0) + 1
    return cnt


NB = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]


def surface(cells):
    cells = set(cells)
    s = 0
    for (x, y, z) in cells:
        for dx, dy, dz in NB:
            if (x + dx, y + dy, z + dz) not in cells:
                s += 1
    return s


def full_cube(n):
    return {(i, j, k) for i in range(n) for j in range(n) for k in range(n)}


def diag_cells(a, b, c):
    """unit cells whose interior meets the open segment (0,0,0)-(a,b,c)."""
    ts = {Fr(0), Fr(1)}
    for L in (a, b, c):
        if L:
            for k in range(1, L):
                ts.add(Fr(k, L))
    ts = sorted(ts)
    cells = set()
    for t0, t1 in zip(ts, ts[1:]):
        t = (t0 + t1) / 2
        cells.add(tuple(floor(t * L) for L in (a, b, c)))
    return len(cells)


def diag_squares(a, b):
    ts = {Fr(0), Fr(1)} | {Fr(k, a) for k in range(1, a)} | {Fr(k, b) for k in range(1, b)}
    ts = sorted(ts)
    return len({(floor((t0 + t1) / 2 * a), floor((t0 + t1) / 2 * b)) for t0, t1 in zip(ts, ts[1:])})


def plane_cut(n, coef, rhs):
    """unit cubes of the n-cube whose interior meets plane coef.x = rhs."""
    cnt = 0
    for i, j, k in product(range(n), repeat=3):
        vals = [coef[0] * (i + u) + coef[1] * (j + v) + coef[2] * (k + w)
                for u, v, w in product((0, 1), repeat=3)]
        if min(vals) < rhs < max(vals):
            cnt += 1
    return cnt


def views(f, s, H, top=None):
    """grid with rows r (depth) and columns c; front sees max over r of column c = f[c];
    side sees max over c of row r = s[r]. top: set of occupied cells (or None = free).
    Returns (min, max) total cubes."""
    R, C = len(s), len(f)
    cells = [(r, c) for r in range(R) for c in range(C)]
    best = [None, None]
    for hs in product(range(H + 1), repeat=R * C):
        h = dict(zip(cells, hs))
        if top is not None and any((h[x] > 0) != (x in top) for x in cells):
            continue
        if all(max(h[(r, c)] for r in range(R)) == f[c] for c in range(C)) and \
           all(max(h[(r, c)] for c in range(C)) == s[r] for r in range(R)):
            t = sum(hs)
            best[0] = t if best[0] is None else min(best[0], t)
            best[1] = t if best[1] is None else max(best[1], t)
    return tuple(best)


def fold(net):
    """net: set of (x,y) squares. Returns dict square -> outward normal after folding,
    or None if two squares land on the same face."""
    start = min(net)
    def neg(v):
        return tuple(-t for t in v)
    state = {start: ((0, 0, -1), (1, 0, 0), (0, 1, 0))}
    stack = [start]
    while stack:
        p = stack.pop()
        n, u, v = state[p]
        for d, (nn, nu, nv) in {(1, 0): (u, neg(n), v), (-1, 0): (neg(u), n, v),
                                 (0, 1): (v, u, neg(n)), (0, -1): (neg(v), u, n)}.items():
            q = (p[0] + d[0], p[1] + d[1])
            if q in net and q not in state:
                state[q] = (nn, nu, nv)
                stack.append(q)
    normals = {q: state[q][0] for q in net}
    if len(set(normals.values())) != 6:
        return None
    return normals


def canon(shape):
    forms = []
    for t in range(8):
        pts = []
        for x, y in shape:
            for _ in range(t % 4):
                x, y = -y, x
            if t >= 4:
                x = -x
            pts.append((x, y))
        mx = min(p[0] for p in pts); my = min(p[1] for p in pts)
        forms.append(tuple(sorted((x - mx, y - my) for x, y in pts)))
    return min(forms)


def free_polyominoes(n):
    shapes = {canon([(0, 0)])}
    for _ in range(n - 1):
        new = set()
        for sh in shapes:
            s = set(sh)
            for x, y in sh:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    q = (x + dx, y + dy)
                    if q not in s:
                        new.add(canon(list(s | {q})))
        shapes = new
    return shapes


def opposite_pairs(net_labels):
    """net_labels: dict square -> label. Returns set of frozenset opposite pairs."""
    normals = fold(set(net_labels))
    pairs = set()
    for p, q in combinations(net_labels, 2):
        if tuple(-t for t in normals[p]) == normals[q]:
            pairs.add(frozenset((net_labels[p], net_labels[q])))
    return pairs


def connected(cells):
    cells = set(cells)
    start = next(iter(cells))
    seen = {start}; st = [start]
    while st:
        x, y, z = st.pop()
        for dx, dy, dz in NB:
            q = (x + dx, y + dy, z + dz)
            if q in cells and q not in seen:
                seen.add(q); st.append(q)
    return len(seen) == len(cells)


out = []
# ---------------- worked examples
c5 = painted_box(5, 5, 5)
out.append(("ex", 1, (c5[3], c5[2], c5[1], c5[0])))
C3 = full_cube(3)
out.append(("ex", 2, (surface(C3 - {(0, 0, 0)}), surface(C3 - {(1, 0, 0)}),
                       surface(C3 - {(1, 1, 0)}))))
out.append(("ex", 3, (diag_cells(6, 10, 15), diag_squares(6, 10))))
out.append(("ex", 4, views((3, 1, 2), (1, 3, 2), 3)))
# Example 5: net of the figure: row of four squares A B C D at (0..3,0),
# E above B at (1,1), F below C at (2,-1). Opposite pairs.
netA = {(0, 0): 'A', (1, 0): 'B', (2, 0): 'C', (3, 0): 'D', (1, 1): 'E', (2, -1): 'F'}
out.append(("ex", 5, sorted(''.join(sorted(p)) for p in opposite_pairs(netA))))
# fact: 11 nets
nets = [sh for sh in free_polyominoes(6) if fold(set(sh)) is not None]
out.append(("fact", "nets", len(nets)))

# ---------------- isomorphs
iso = {}
iso[1] = painted_box(4, 4, 4)[1]
iso[2] = painted_box(6, 6, 6)[0]
iso[3] = painted_box(10, 10, 10)[2]
iso[4] = painted_box(3, 4, 5)[0]
iso[5] = painted_box(3, 4, 5)[1]
iso[6] = surface({(i, 0, 0) for i in range(10)})
two = {(i, j, k) for i in range(4) for j in range(2) for k in range(2)}
iso[7] = surface(two)
iso[8] = diag_squares(12, 18)
iso[9] = diag_cells(3, 4, 5)
# net: row 1 2 3 4, square 5 above 2, square 6 below 3; max vertex sum
net10 = {(0, 0): 1, (1, 0): 2, (2, 0): 3, (3, 0): 4, (1, 1): 5, (2, -1): 6}
nrm = fold(set(net10))
best = 0
for p, q, r in combinations(net10, 3):
    a, b, c = nrm[p], nrm[q], nrm[r]
    # three faces meet at a vertex iff normals are pairwise perpendicular
    if all(sum(x * y for x, y in zip(u, v)) == 0 for u, v in ((a, b), (b, c), (a, c))):
        best = max(best, net10[p] + net10[q] + net10[r])
iso[10] = best
# three standard dice stacked; top face of top die shows 2
iso[11] = 7 + 7 + (7 - 2)
iso[12] = [n for n in range(3, 30) if painted_box(n, n, n)[1] == painted_box(n, n, n)[0]]
iso[13] = [n for n in range(3, 30) if n ** 3 - painted_box(n, n, n)[0] == 386]
iso[14] = painted_box(4, 4, 4, {'x0', 'x1', 'y0', 'y1'})[0]
iso[15] = surface(C3 - {(1, j, 1) for j in range(3)})
stair = {(i, 0, k) for i in range(5) for k in range(i + 1)}
iso[16] = surface(stair)
iso[17] = diag_cells(7, 7, 7)
iso[18] = diag_squares(20, 15)
iso[19] = plane_cut(3, (1, 1, 1), Fr(9, 2))
iso[20] = plane_cut(4, (1, 1, 0), 4)
mn, mx = views((2, 3, 1), (3, 3, 2), 3)
iso[21] = mn
iso[22] = mx
# random unit cube of painted 3x3x3, rolled: P(top painted)
pc = painted_box(3, 3, 3)
iso[23] = Fr(sum(k * v for k, v in pc.items()), 27 * 6)
iso[24] = diag_squares(4, 6)
# five unit cubes touching only along edges (diagonal staircase in a plane)
iso[25] = surface({(i, 0, i) for i in range(5)})
sponge = {(i, j, k) for i, j, k in product(range(3), repeat=3)
          if [i, j, k].count(1) < 2}
iso[26] = (len(sponge), surface(sponge))
iso[27] = diag_cells(120, 84, 70)
# 8 unit cubes, connected solid, face gluing: max SA - min SA.
# max: connected => >= 7 glued pairs, line achieves 7.  min: search all 8-subsets
# of the 3x3x3 block (the Loomis-Whitney bound in the answer note shows 12 contacts max).
line8 = {(i, 0, 0) for i in range(8)}
cells27 = sorted(full_cube(3))
minsa = min(surface(s) for s in combinations(cells27, 8) if connected(s))
iso[28] = (surface(line8), minsa, surface(line8) - minsa)
# views with a top view: 3x3, all cells except the centre occupied
top = {(r, c) for r in range(3) for c in range(3)} - {(1, 1)}
iso[29] = views((2, 1, 3), (3, 2, 1), 3, top)
# max number removable from 3x3x3 keeping front, top, side views full 3x3 squares
latin = {(i, j, (i + j) % 3) for i in range(3) for j in range(3)}
proj_ok = all(len({(p[a], p[b]) for p in latin}) == 9 for a, b in ((0, 1), (1, 2), (0, 2)))
assert proj_ok and len(latin) == 9  # lower bound 9: one cube per front line of sight
iso[30] = 27 - len(latin)

for kind, n, v in out:
    print(f"{kind} {n}: {v}")
for n in range(1, 31):
    print(f"iso {n}: {iso[n]}")
