from fractions import Fraction as F
from math import floor, ceil
import sympy as sp
def out(tag, v): print(f"{tag}: {v}")
def line(p1, p2):
    (x1, y1), (x2, y2) = p1, p2
    m = F(y2 - y1, x2 - x1) if not isinstance(y2, F) else (F(y2) - y1) / (x2 - x1)
    return lambda x: y1 + m * (x - x1)
x, y = sp.symbols('x y')

# ---- worked examples
Q = line((0, -10), (100, 140))
out("ex 1", [c for c in range(-500, 500) if Q(c) == c])
cost = line((5, 170), (9, 270)); out("ex 2", cost(12))
vol_ft3 = F(20) * 15 * F(4, 12); out("ex 3", f"{vol_ft3} ft^3 = {vol_ft3/27} yd^3 -> buy {ceil(vol_ft3/27)}")
out("ex 4", [4*q for q in range(1, 100) if 25*q + 10*3*q == 495])
cand = line((0, 30), (2, 24)); out("ex 5", [t for t in range(0, 20) if cand(t) == 9])

# ---- isomorphs
out("iso 1", sp.solve(2*x + 7 - 31, x))
out("iso 2", [a + 4 for a in range(-200, 200, 2) if a + (a+2) + (a+4) == 138])
out("iso 3", 3 * 12**2)
out("iso 4", 2 * 3**3)
out("iso 5", floor(F(1000, 120)))
out("iso 6", ceil(F(150, 44)))
pl = line((2, 150), (5, 285)); out("iso 7", pl(0))
out("iso 8", F(72 * 1000, 3600))
sp_ = line((2, 12), (5, 18)); out("iso 9", sp_(0))
out("iso 10", F(27 * 15, 9))
out("iso 11", [t for t in range(0, 10000) if 1500 + 10*t == 2500 + 5*t])
out("iso 12", [n for n in range(0, 31) if 5*n + 10*(30 - n) == 240])
out("iso 13", [s for s in range(1, 100) if 4*s + 20 == 2*(s + 20)])
out("iso 14", 3 * 9)
out("iso 15", ceil(F(3 * 18, 4)))
tr = line((2015, 4), (2019, 10)); out("iso 16", [yr for yr in range(2000, 2100) if tr(yr) == 19])
out("iso 17", F(50 * 40 * 30, 1000))
out("iso 18", (12 * 12 // 8) * (10 * 12 // 8), )
AB = line((10, -20), (60, 180)); out("iso 19", AB(35))
out("iso 20", [a for a in range(-1000, 1000) if AB(a) == a])
CF = lambda c: F(9, 5) * c + 32
out("iso 21", [(c, CF(c)) for c in range(-1000, 1000) if CF(c) == 2 * c])
out("iso 22", sp.solve(sp.Rational(6, 5) * sp.Rational(4, 5) * x - 48, x))
out("iso 23", 100 * 2**1)  # doubling every hour, one hour after noon
out("iso 24", f"{1750 // 300} glasses, {1750 % 300} mL left")
out("iso 25", F(24 * 11 * 21, 231))
units = F(23, 10) / F(1, 5)  # number of fifths of a mile
fare = F(350, 100) + F(40, 100) * ceil(units - 1)
out("iso 26", f"{float(fare):.2f}")
out("iso 27", sp.solve(sp.Rational(3, 4) * x - sp.Rational(1, 3) * x - 40, x))
pr = line((400, 26), (600, 34)); out("iso 28", pr(1000))
l, w = sp.symbols('l w')
sol = sp.solve([(l + 3)*(w - 2) - l*w, (l - 2)*(w + 3) - l*w - 15], [l, w], dict=True)
out("iso 29", [(s[l], s[w], s[l]*s[w]) for s in sol])
out("iso 30", F(1800 * 50**3, 100**3))

# ---- companion checks
c1 = line((4, F(11)), (9, F(37, 2)))
out("companion 2023AMC10A-8", max(m for m in range(0, 200) if c1(m) <= 40))
