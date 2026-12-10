# Verification for archetype double-counting-and-eulers-formula
from itertools import combinations, product
from fractions import Fraction
import math

def euler_V(E, F): return 2 - F + E

def polyhedron_from_faces(faces):
    """faces: list of vertex-index cycles. Return V,E,F and degree dict; checks each edge in 2 faces."""
    edges = {}
    for f in faces:
        for i in range(len(f)):
            e = frozenset((f[i], f[(i+1) % len(f)]))
            edges[e] = edges.get(e, 0) + 1
    assert all(c == 2 for c in edges.values())
    verts = set(v for f in faces for v in f)
    deg = {v: 0 for v in verts}
    for e in edges:
        for v in e: deg[v] += 1
    return len(verts), len(edges), len(faces), deg

def prism(n):
    faces = [list(range(n)), list(range(n, 2*n))[::-1]]
    faces += [[i, (i+1) % n, n+(i+1) % n, n+i] for i in range(n)]
    return faces

def antiprism(n):
    faces = [list(range(n)), list(range(n, 2*n))[::-1]]
    for i in range(n):
        faces.append([i, (i+1) % n, n+i])
        faces.append([(i+1) % n, n+(i+1) % n, n+i])
    return faces

# ---- worked examples ----
# ex1: all faces triangles, degrees 5 or 6, F=32 -> number of degree-6 vertices
F = 32; E = 3*F//2; V = euler_V(E, F)
sols = [(a, b) for a in range(V+1) for b in range(V+1) if a+b == V and 5*a+6*b == 2*E]
print("ex 1:", sols, "-> degree-6 count", sols[0][1])
# ex2: clubs of 4, each student in 3 clubs, 12 students -> clubs; 15 students?
print("ex 2:", Fraction(12*3, 4), Fraction(15*3, 4))
# ex3: dodecahedron labels 1..20, each vertex on 3 faces
tot = 3*sum(range(1, 21)); print("ex 3:", tot, math.ceil(Fraction(tot, 12)))
# ex4: 12 pentagons, 20 hexagons, degree 3
E = (12*5+20*6)//2; V = 2*E//3; print("ex 4:", V, E, V-E+32)
# ex5: K5 and K33 versus bounds
print("ex 5:", "K5 E=10 vs 3V-6 =", 3*5-6, "; K33 E=9 vs 2V-4 =", 2*6-4)

# ---- isomorphs ----
out = {}
out[1] = sum([1,2,2,3,3,4,4,5,6])//2
out[2] = 12*5//2
out[3] = 2 - 8 + 18
V, E, F, _ = polyhedron_from_faces(prism(6)); 
# hexagonal bipyramid has V=8,E=18,F=12 (existence)
bip = [[0, i, (i+1) % 6 + 0] for i in range(0)]  # built below
bip = [[6, i, (i+1) % 6] for i in range(6)] + [[7, (i+1) % 6, i] for i in range(6)]
assert polyhedron_from_faces(bip)[:3] == (8, 18, 12)
E4 = 20*3//2; out[4] = euler_V(E4, 20)
n = 30//2; out[5] = n+1  # pyramid with n-gon base has 2n edges, n+1 faces
V, E, F, _ = polyhedron_from_faces(prism(9)); out[6] = V+E+F
out[7] = 9*6//3
# 8: cubic polyhedron, F=14 -> V
out[8] = [V for V in range(1, 200) if 3*V % 2 == 0 and V - 3*V//2 + 14 == 2][0]
# 9: 6x6 grid unit segments (brute force)
segs = set()
for i in range(6):
    for j in range(6):
        for s in [((i,j),(i+1,j)),((i,j),(i,j+1)),((i+1,j),(i+1,j+1)),((i,j+1),(i+1,j+1))]:
            segs.add(s)
out[9] = len(segs)
# 10: 4x4x4 face-adjacent pairs
cells = list(product(range(4), repeat=3))
out[10] = sum(1 for a, b in combinations(cells, 2) if sum(abs(x-y) for x, y in zip(a, b)) == 1)
# 11: sum of sizes of all subsets of {1..10}
out[11] = sum(bin(m).count("1") for m in range(1 << 10))
# 12: sum over 3-subsets of {1..8} of element sums
out[12] = sum(sum(c) for c in combinations(range(1, 9), 3))
# 13: 6 squares + 8 hexagons, degree 3 -> E
out[13] = (6*4+8*6)//2
# 14: triangulated with V=30 -> F
out[14] = [F for F in range(1, 200) if 3*F % 2 == 0 and 30 - 3*F//2 + F == 2][0]
# octahedron: vertices +-x,+-y,+-z; faces = sign octants
octv = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
octf = list(product([1,-1], repeat=3))
labels = dict(zip(octf, range(1, 9)))
def on(v, f): return any(v[k] == f[k] for k in range(3))
out[15] = sum(sum(labels[f] for f in octf if on(v, f)) for v in octv)
# 16: icosahedron, vertex labels 1..12, edge = sum of endpoints
phi = (1+5**0.5)/2
ico = []
for a, b in product([1,-1], repeat=2):
    ico += [(0, a, b*phi), (a, b*phi, 0), (b*phi, 0, a)]
d2 = lambda p, q: sum((x-y)**2 for x, y in zip(p, q))
ico_edges = [(i, j) for i, j in combinations(range(12), 2) if abs(d2(ico[i], ico[j]) - 4) < 1e-9]
assert len(ico_edges) == 30
out[16] = sum((i+1)+(j+1) for i, j in ico_edges)
out[17] = 2 - 10 + 17
out[18] = 3*12 - 6
# 19: icosahedron space diagonals (faces are triangles: no face diagonals)
out[19] = math.comb(12, 2) - 30
# 20: 25 towns, each odd degree: sum of degrees odd -> impossible
out[20] = "No" if (25 * 1) % 2 == 1 else "Yes"
# 21: 13 students: k with degree 5, 13-k with degree 4; largest graphic k
def graphic(seq):
    seq = sorted(seq, reverse=True)
    if sum(seq) % 2: return False
    n = len(seq)
    for k in range(1, n+1):
        if sum(seq[:k]) > k*(k-1) + sum(min(d, k) for d in seq[k:]): return False
    return True
out[21] = max(k for k in range(14) if graphic([5]*k + [4]*(13-k)))
# 22: pentagons + 30 hexagons, degree 3 -> V
p = [p for p in range(100) if (lambda E: (2*E) % 3 == 0 and 2*E//3 - E + p + 30 == 2)(Fraction(5*p+180, 2)) ][0]
E = (5*p + 180)//2; out[22] = 2*E//3
# 23: t+q=10, all degree 4 -> t; witness square antiprism
sols = []
for t in range(11):
    q = 10 - t
    if (3*t+4*q) % 2: continue
    E = (3*t+4*q)//2
    if E % 2: continue
    V = E//2
    if V - E + 10 == 2: sols.append(t)
V, E, F, deg = polyhedron_from_faces(antiprism(4)); assert F == 10 and set(deg.values()) == {4}
out[23] = sols
# 24: triangles + hexagons, degree 3: sum (6-s) = 12 -> 3t = 12
out[24] = 12//3
# 25: knight moves on 8x8
sq = list(product(range(8), repeat=2))
out[25] = sum(1 for a, b in combinations(sq, 2) if sorted([abs(a[0]-b[0]), abs(a[1]-b[1])]) == [1, 2])
# 26: 9 points, each pair on exactly one 3-point line: AG(2,3) witness
pts = list(product(range(3), repeat=2))
lines = set()
for a, b in combinations(pts, 2):
    c = tuple((-x-y) % 3 for x, y in zip(a, b))
    lines.add(frozenset([a, b, c]))
assert all(sum(1 for L in lines if {a, b} <= L) == 1 for a, b in combinations(pts, 2))
out[26] = (len(lines), math.comb(9, 2)//3)
# 27: cube faces labelled 2,3,5,7,11,13; vertex = sum of 3 faces; edge = sum of endpoints
cubev = list(product([0,1], repeat=3))
faces = [(k, s) for k in range(3) for s in (0, 1)]
flab = dict(zip(faces, [2,3,5,7,11,13]))
vval = {v: sum(flab[(k, v[k])] for k in range(3)) for v in cubev}
cedges = [(a, b) for a, b in combinations(cubev, 2) if sum(x != y for x, y in zip(a, b)) == 1]
out[27] = sum(vval[a]+vval[b] for a, b in cedges)
# 28: 4 disjoint triangles: V-E+F (faces: 4 interiors + 1 outer)
out[28] = 12 - 12 + 5
# 29: picture frame polyhedron
o = [0,1,2,3]; i_ = [4,5,6,7]; O = [8,9,10,11]; I = [12,13,14,15]  # top outer, top inner, bottom outer, bottom inner
fr = []
for k in range(4):
    k1 = (k+1) % 4
    fr.append([o[k], o[k1], i_[k1], i_[k]])        # top trapezoid
    fr.append([O[k], I[k], I[k1], O[k1]])          # bottom trapezoid
    fr.append([o[k], O[k], O[k1], o[k1]])          # outer wall
    fr.append([i_[k], i_[k1], I[k1], I[k]])        # inner wall
V, E, F, _ = polyhedron_from_faces(fr); out[29] = V - E + F
# 30: triangle-free planar on 10 vertices: 2V-4, witness K_{2,8}
out[30] = (2*10 - 4, 2*8)
for k in range(1, 31):
    print(f"iso {k}: {out[k]}")
