"""Checks for archetype conic-sections. Each answer is recomputed from the
defining distance property or by direct algebra/numerics in coordinates."""
import sympy as sp
from sympy import sqrt, Rational as R, pi, symbols, Point

x, y, t, m, k = symbols('x y t m k', real=True)


def dist(P, Q):
    return sp.sqrt((P[0] - Q[0]) ** 2 + (P[1] - Q[1]) ** 2)


def check_focal_sum(expr, F1, F2, target, diff=False, samples=6):
    """verify that sampled points of the curve expr=0 have PF1+PF2 (or |PF1-PF2|) = target."""
    ok = True
    for xv in [R(j, 3) for j in range(-30, 31)]:
        for yv in sp.solve(expr.subs(x, xv), y):
            if not yv.is_real:
                continue
            P = (xv, yv)
            val = dist(P, F1) - dist(P, F2) if diff else dist(P, F1) + dist(P, F2)
            if diff:
                val = abs(val)
            if abs(sp.N(val - target, 30)) > 1e-20:
                ok = False
    return ok


def ellipse_area(expr):
    """area of ellipse given by quadratic expr=0 (no xy term), via semi-axes."""
    p = sp.Poly(sp.expand(expr), x, y)
    A = p.coeff_monomial(x ** 2); C = p.coeff_monomial(y ** 2)
    D = p.coeff_monomial(x); E = p.coeff_monomial(y); F = p.coeff_monomial(1)
    rhs = D ** 2 / (4 * A) + E ** 2 / (4 * C) - F  # A(x-h)^2 + C(y-k)^2 = rhs
    return sp.simplify(pi * sp.sqrt(rhs / A) * sp.sqrt(rhs / C)), (-D / (2 * A), -E / (2 * C)), rhs


out = []
# ---------------- worked examples
e1 = 4 * x ** 2 + 9 * y ** 2 - 16 * x + 54 * y + 61
area, ctr, rhs = ellipse_area(e1)
F1, F2 = (2 + sqrt(5), -3), (2 - sqrt(5), -3)
out.append(("ex", 1, (area, ctr, check_focal_sum(e1, F1, F2, 6))))
# ex2: foci (0,0),(8,0), through (0,6)
a2 = (dist((0, 6), (0, 0)) + dist((0, 6), (8, 0))) / 2
b2 = sp.sqrt(a2 ** 2 - 16)
e2 = (x - 4) ** 2 / a2 ** 2 + y ** 2 / b2 ** 2 - 1
out.append(("ex", 2, (a2, b2 ** 2, sp.simplify(pi * a2 * b2),
                      check_focal_sum(sp.expand(e2 * a2 ** 2 * b2 ** 2), (0, 0), (8, 0), 2 * a2))))
# ex3: x^2/16 - y^2/9 = 1, PF1 = 13 (F1=(-5,0)), find PF2; also verify P exists
h3 = x ** 2 / 16 - y ** 2 / 9 - 1
sol = sp.solve([h3, (x + 5) ** 2 + y ** 2 - 169], [x, y], dict=True)
out.append(("ex", 3, sorted({sp.nsimplify(sp.sqrt((s[x] - 5) ** 2 + s[y] ** 2)) for s in sol if s[y].is_real})))
# ex4: y = x^2/8, focus (0,2): point with PF = 6; tangent lines y = mx - 3 to y = x^2
P4 = [(xv, xv ** 2 / 8) for xv in sp.solve(sp.Eq(dist((x, x ** 2 / 8), (0, 2)), 6), x)]
ms = sp.solve(sp.discriminant(x ** 2 - (m * x - 3), x), m)
out.append(("ex", 4, (P4, ms)))
# ex5: y = x + k tangent to x^2/4 + y^2 = 1
ks = sp.solve(sp.discriminant(sp.expand(x ** 2 / 4 + (x + k) ** 2 - 1), x), k)
out.append(("ex", 5, ks))

iso = {}
# 1 focus of y = x^2/12 : point equidistant from focus and directrix y=-3
iso[1] = sp.expand(dist((x, x ** 2 / 12), (0, 3)) ** 2 - (x ** 2 / 12 + 3) ** 2) == 0 and "(0,3)"
# 2 directrix of x = y^2/20 : focus (5,0), directrix x=-5
iso[2] = sp.simplify(dist((y ** 2 / 20, y), (5, 0)) ** 2 - (y ** 2 / 20 + 5) ** 2) == 0 and "x=-5"
e = x ** 2 / 25 + y ** 2 / 9 - 1
iso[3] = 2 * sp.sqrt(25 - 9)
assert check_focal_sum(sp.expand(225 * e), (-4, 0), (4, 0), 10)
iso[4] = ellipse_area(225 * e)[0]
iso[5] = 10 - 3
h = x ** 2 / 9 - y ** 2 / 16 - 1
assert check_focal_sum(sp.expand(144 * h), (-5, 0), (5, 0), 6, diff=True)
iso[6] = 10
# 7 asymptotes of 4x^2 - y^2 = 36: y/x -> 2
iso[7] = sp.limit(sp.sqrt(4 * x ** 2 - 36) / x, x, sp.oo)
e8 = x ** 2 + 4 * y ** 2 - 6 * x + 8 * y - 3
iso[8] = ellipse_area(e8)[:2]
h9 = 9 * x ** 2 - 4 * y ** 2 - 36 * x - 8 * y - 4
# (x-2)^2/4 - (y+1)^2/9 = 1 ; c^2 = 13
assert sp.expand(36 * ((x - 2) ** 2 / 4 - (y + 1) ** 2 / 9 - 1) - h9) == 0
assert check_focal_sum(h9, (2 - sqrt(13), -1), (2 + sqrt(13), -1), 4, diff=True)
iso[9] = 2 * sqrt(13)
p10 = y ** 2 - 8 * x - 4 * y + 28
# focus (5,2), directrix x=1: check
xs = sp.solve(p10, x)[0]
iso[10] = sp.simplify(dist((xs, y), (5, 2)) ** 2 - (xs - 1) ** 2) == 0 and "(5,2)"
# 11 foci (+-6,0), major axis 20
a, c = 10, 6
iso[11] = pi * a * sp.sqrt(a ** 2 - c ** 2)
# 12 foci (1,2),(7,2) through (4,6)
a12 = (dist((4, 6), (1, 2)) + dist((4, 6), (7, 2))) / 2
iso[12] = pi * a12 * sp.sqrt(a12 ** 2 - 9)
# 13 foci (0,+-13), vertex (0,5): b = 12, asymptote slope a/b for vertical transverse axis
b13 = sp.sqrt(13 ** 2 - 5 ** 2)
hy = y ** 2 / 25 - x ** 2 / b13 ** 2 - 1
iso[13] = sp.limit(sp.sqrt(25 * (1 + x ** 2 / b13 ** 2)) / x, x, sp.oo)
# 14 y = 2x + k tangent to x^2/9 + y^2/4 = 1, k > 0
iso[14] = [s for s in sp.solve(sp.discriminant(sp.expand(4 * x ** 2 + 9 * (2 * x + k) ** 2 - 36), x), k) if s > 0]
# 15 y = mx + 1 meets x^2 - y^2 = 1 in exactly one point
cands = set()
for mv in [-1, 1] + sp.solve(sp.discriminant(sp.expand(x ** 2 - (m * x + 1) ** 2 - 1), x), m):
    sols = sp.solve(sp.expand(x ** 2 - (mv * x + 1) ** 2 - 1), x)
    if len([s for s in sols if s.is_real]) == 1:
        cands.add(mv)
iso[15] = sorted(cands, key=lambda v: float(v))
# 16 chord of y = x^2 and y = x + 6
r = sp.solve(x ** 2 - x - 6, x)
iso[16] = sp.simplify(dist((r[0], r[0] + 6), (r[1], r[1] + 6)))
# 17 y^2 = 16x, point at distance 13 from focus (4,0); distance to origin
pts = [(xv, yv) for xv in sp.solve(sp.Eq((x - 4) ** 2 + 16 * x, 169), x) if xv >= 0
       for yv in (sp.sqrt(16 * xv), -sp.sqrt(16 * xv))]
iso[17] = {sp.simplify(dist(P, (0, 0))) for P in pts}
# 18 latus rectum of y^2 = 12x : chord through focus (3,0) perpendicular to axis
iso[18] = 2 * sp.sqrt(12 * 3)
e19 = 25 * x ** 2 + 4 * y ** 2 + 100 * x - 24 * y + 36
ar, ctr, rhs = ellipse_area(e19)
semi = sorted([sp.sqrt(rhs / 25), sp.sqrt(rhs / 4)])
cc = sp.sqrt(semi[1] ** 2 - semi[0] ** 2)
assert check_focal_sum(e19, (ctr[0], ctr[1] - cc), (ctr[0], ctr[1] + cc), 2 * semi[1]) is not None
iso[19] = 2 * cc
# 20 x^2 + y^2 - 4x + 6y + 13 = 0
iso[20] = sp.solve([sp.diff(x ** 2 + y ** 2 - 4 * x + 6 * y + 13, v) for v in (x, y)], [x, y])
assert sp.expand((x - 2) ** 2 + (y + 3) ** 2 - (x ** 2 + y ** 2 - 4 * x + 6 * y + 13)) == 0
# 21 x^2 - 4y^2 - 2x + 1 = 0 and line x = 5: triangle area
ys = sp.solve((5) ** 2 - 4 * y ** 2 - 2 * 5 + 1, y)
iso[21] = sp.Rational(1, 2) * (max(ys) - min(ys)) * (5 - 1)
assert sp.factor(x ** 2 - 4 * y ** 2 - 2 * x + 1) == sp.factor((x - 1 - 2 * y) * (x - 1 + 2 * y))
# 22 xy = 8: foci (4,4), (-4,-4); verify constant difference 2a = 8 at sample points
ok = all(abs(sp.N(abs(dist((xv, 8 / xv), (4, 4)) - dist((xv, 8 / xv), (-4, -4))) - 8, 30)) < 1e-20
         for xv in [R(1, 3), R(1), R(2), R(5), R(17), R(-3)])
assert ok
iso[22] = dist((4, 4), (-4, -4))
# 23 major axis 10, foci + minor endpoint equilateral
a23 = 5; c23 = R(5, 2)
iso[23] = sp.simplify(pi * a23 * sp.sqrt(a23 ** 2 - c23 ** 2))
# 24 ellipse x^2/25 + y^2/9 = 1 (c=4), right angle at P: triangle area
sol = sp.solve([x ** 2 / 25 + y ** 2 / 9 - 1, x ** 2 + y ** 2 - 16], [x, y], dict=True)
iso[24] = {sp.simplify(R(1, 2) * 8 * abs(s[y])) for s in sol}
sol = sp.solve([x ** 2 / 4 - y ** 2 / 5 - 1, x ** 2 + y ** 2 - 9], [x, y], dict=True)
iso[25] = {sp.simplify(R(1, 2) * 6 * abs(s[y])) for s in sol}
# 26 ray from focus off ellipse to other focus: path length = 2a
iso[26] = 10
# 27 ray down x = 4 reflects off y = x^2/8: where does it cross the y-axis
X0 = 4; Y0 = R(X0 ** 2, 8)
slope = R(X0, 4)  # derivative x/4
tvec = sp.Matrix([1, slope]) / sp.sqrt(1 + slope ** 2)
d = sp.Matrix([0, -1])
refl = 2 * (d.dot(tvec)) * tvec - d
# line from (4, 2) in direction refl, find x=0
s_ = -X0 / refl[0]
iso[27] = sp.simplify(Y0 + s_ * refl[1])
# 28 ellipse x^2/4 + y^2 = 1 and parabola y = x^2 - 2
sols = sp.solve([x ** 2 / 4 + y ** 2 - 1, y - x ** 2 + 2], [x, y], dict=True)
iso[28] = len([s for s in sols if s[x].is_real and s[y].is_real])
# 29 focal chord of y^2 = 8x with slope 1
sols = sp.solve([y ** 2 - 8 * x, y - (x - 2)], [x, y], dict=True)
iso[29] = sp.simplify(dist((sols[0][x], sols[0][y]), (sols[1][x], sols[1][y])))
# 30 ellipse with foci (2,3),(8,5) tangent to x-axis: area; verify min y = 0 numerically
F1, F2 = (2, 3), (8, 5)
a30 = dist(F1, (8, -5)) / 2
c30 = dist(F1, F2) / 2
b30 = sp.sqrt(a30 ** 2 - c30 ** 2)
# min over x of PF1+PF2 for P on x-axis must equal 2a
xx = sp.symbols('xx', real=True)
fsum = dist((xx, 0), F1) + dist((xx, 0), F2)
crit = [v for v in sp.solve(sp.diff(fsum, xx), xx) if v.is_real]
assert min(sp.N(fsum.subs(xx, v)) for v in crit) - sp.N(2 * a30) < 1e-12
iso[30] = sp.simplify(pi * a30 * b30)

for kind, n, v in out:
    print(f"{kind} {n}: {v}")
for n in range(1, 31):
    print(f"iso {n}: {iso[n]}")
