import sympy as sp
from fractions import Fraction as Fr
x, t, h, k, a = sp.symbols('x t h k a', real=True)

def real_roots(expr, var=x):
    return sorted(set(sp.real_roots(sp.Poly(sp.expand(expr), var))))

def vertex(expr):
    xv = sp.solve(sp.diff(expr, x), x)[0]
    return (xv, sp.simplify(expr.subs(x, xv)))

# ---- worked examples
# ex1: f=x^2-6x+5 ; y=2f(x+1)-3 : vertex, roots
f = x**2-6*x+5
g = 2*f.subs(x, x+1)-3
print("ex 1:", vertex(g), real_roots(f.subs(x, x+1)), "y-int", g.subs(x,0))
# ex2: f=(2x+1)/(x-3), inverse; solve f(x)=f^{-1}(x)
fx = (2*x+1)/(x-3)
y = sp.symbols('y')
inv = sp.solve(sp.Eq((2*y+1)/(y-3), x), y)[0]
print("ex 2:", sp.simplify(inv), sp.simplify(sp.simplify(fx.subs(x, inv)) - x), sp.solve(sp.Eq(fx, inv), x))
# ex3: f=(x^3+6)/7, real solutions of f(f(x))=x
fx = (x**3+6)/7
print("ex 3:", real_roots(sp.numer(sp.together(fx.subs(x, fx)-x))))
# ex4: integers k with x^3-3x = k having 3 real roots
print("ex 4:", [kk for kk in range(-10, 11) if len(real_roots(x**3-3*x-kk)) == 3])
# ex5: f odd, g even, f+g = 2^x + x ; g(2)
print("ex 5:", sp.Rational(1,2)*((2**2+2) + (sp.Rational(1,4)-2)))

# ---- isomorphs
ans = {}
ans[1] = (fx := (3*x-2)/(x+4), sp.solve(sp.Eq(fx, 1), x))[1]
F = lambda v: 2*v+3; G = lambda v: v*v-1
ans[2] = F(G(2)) - G(F(2))
ans[3] = vertex((2*(x-1)**2+3).subs(x, x+4) - 5)
ans[4] = (sp.solve(sp.Eq(x**3+1, 28), x), sp.solve(sp.Eq(x**3+1, -7), x))
ans[4] = 3 + (-2)
# 5 point (2,5) on y=f(x); y=3f(x/2)-1 passes through
ans[5] = (4, 3*5-1)
f = x**2-6*x+5
ans[6] = vertex(-f.subs(x, x+2)+3)
ans[7] = [n for n in range(-20, 21) if 6-n-n*n >= 0 and n != -1]
ans[7] = len(ans[7])
roots = [-2, 1, 5]
ans[8] = sum(Fr(r+4, 2) for r in roots)
q = x**2-4*x+7
ans[9] = (min(q.subs(x, v) for v in [0, 2, 5]), max(q.subs(x, v) for v in [0, 2, 5]))
ans[10] = -7 + 9
# 11: f = a x^3 + b x + 5, f(-4)=2 -> f(4)
A, B = sp.symbols('A B')
fx = A*x**3+B*x+5
odd = 2-5
ans[11] = -odd + 5
# check with a concrete instance: A=0, B: -4B+5=2 -> B=3/4
assert (fx.subs({A:0, B:sp.Rational(3,4)})).subs(x, 4) == 8
# 12: reflect y=x^2+bx+c over y-axis, shift up 3, equals x^2-4x+10
b, c = sp.symbols('b c')
e = sp.expand(((x)**2 + b*x + c).subs(x, -x) + 3 - (x**2-4*x+10))
sol = sp.solve(sp.Poly(e, x).coeffs(), [b, c])
ans[12] = sol[b]+sol[c]
# 13: (3-a)^2 + a = 5
ans[13] = len(sp.solve(sp.Eq((3-a)**2 + a, 5), a))
# 14: integers in domain of sqrt(x-1) o (9-x^2)
ans[14] = len([n for n in range(-20, 21) if 9-n*n-1 >= 0])
# 15: f(x)=x^3+x-8 ; f(x) = f^{-1}(x): f increasing so f(x)=x
ans[15] = real_roots(x**3+x-8-x)
# 16: (ax+1)/(x-2) self-inverse
fa = (a*x+1)/(x-2)
comp = sp.simplify(fa.subs(x, fa) - x)
ans[16] = [v for v in sp.solve(sp.numer(sp.together(comp)).as_poly(x).coeffs(), a)]
# 17: intersections y=x^2-4 and y=|x|
ans[17] = len([r for r in real_roots(x**2-x-4) if r >= 0]) + len([r for r in real_roots(x**2+x-4) if r < 0])
# 18: even f, f=x^2-4x on x>=0, f(x)=-3
pos = [r for r in real_roots(x**2-4*x+3) if r >= 0]
ans[18] = len(set(pos) | set(-r for r in pos))
# 19: ball h(t)=-5t^2+20t+1, second ball h(t-3)+4 : time and height of max
H = -5*t**2+20*t+1
H2 = H.subs(t, t-3)+4
tm = sp.solve(sp.diff(H2, t), t)[0]
ans[19] = (tm, H2.subs(t, tm))
# 20: f(x)=3-x, f(f(x))=x identity
ans[20] = sp.simplify((3-(3-x)) - x) == 0 and "infinitely many"
# 21: f=-x^3, f(f(x))=x
ans[21] = real_roots(-(-x**3)**3 - x)
# 22: odd f, f=x^2-2x for x>0; f(x)=1: sum of solutions
s1 = [r for r in sp.solve(x**2-2*x-1, x) if r > 0]
s2 = [r for r in sp.solve(-((-x)**2-2*(-x)) - 1, x) if r < 0]
ans[22] = (s1 + s2, sp.simplify(sum(s1+s2)))
# 23: g(x)=x^4-4x^2, y=g(x-h) through (0,-3): g(-h)=-3
ans[23] = len(real_roots(sp.expand((-h)**4-4*h**2+3), h))
# 24: integers k: y=k meets x^4-8x^2 in exactly 4 points
ans[24] = len([kk for kk in range(-40, 40) if len(real_roots(x**4-8*x**2-kk)) == 4])
# 25: 2^x = x^2 number of real solutions (sign changes on a fine grid + check)
import math
fn = lambda v: 2**v - v*v
grid = [i/1000 for i in range(-10000, 10001)]
cnt = 0
for u, v in zip(grid, grid[1:]):
    if fn(u) == 0: cnt += 1
    elif fn(u)*fn(v) < 0: cnt += 1
ans[25] = cnt  # beyond x=10, 2^x > x^2 always; for x<-10, 2^x - x^2 <0
# 26: area enclosed by y=|x-2|-3 and y=-|x+1|+4
def shoelace(P):
    return abs(sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P))))/2
P = [(2,-3),(4,-1),(-1,4),(-3,2)]
for (px,py) in P:
    assert abs(px-2)-3 <= py+1e-9 and py <= -abs(px+1)+4+1e-9
# numeric area check
N=4000; area=0.0
for i in range(N):
    xm = -5 + 10*(i+0.5)/N
    top = -abs(xm+1)+4; bot = abs(xm-2)-3
    if top > bot: area += (top-bot)*10/N
ans[26] = (shoelace(P), round(area, 3))
# 27: integers c: |x^2-4x| = c has exactly 4 real solutions
def nsol(cc):
    if cc < 0: return 0
    s = set(real_roots(x**2-4*x-cc)) | set(real_roots(x**2-4*x+cc))
    return len(s)
ans[27] = len([cc for cc in range(-10, 30) if nsol(cc) == 4])
# 28: f(x)=x^3 + ... odd shift: f=x^3-3x^2 shifted h right k up becomes odd
fx = x**3-3*x**2
gx = sp.expand(fx.subs(x, x-h)+k)
# odd: even-degree coefficients vanish
s = sp.solve([gx.coeff(x, 2), gx.coeff(x, 0)], [h, k], dict=True)
ans[28] = [(d[h], d[k], d[h]+d[k]) for d in s]
# 29: f=x^2+4x+2 ; real solutions of f(f(x))=x
fx = x**2+4*x+2
ans[29] = real_roots(fx.subs(x, fx)-x)
# 30: f=(x^3+4)/5 ; sum of squares of real solutions of f(f(x))=x
fx = (x**3+4)/5
rr = sp.Poly(sp.numer(sp.together(fx.subs(x, fx)-x)), x)
rts = [r for r in sp.Poly(rr).nroots() if abs(sp.im(r)) < 1e-12]
ans[30] = (len(rts), round(sum(sp.re(r)**2 for r in rts), 9))
for i in range(1, 31):
    print(f"iso {i}: {ans[i]}")

# companion: f(x)=x^3-6x^2+11x ; nonzero b with f(4b)=6 ; sum
bb = sp.symbols('bb', real=True)
sols = real_roots(sp.expand((4*bb)**3-6*(4*bb)**2+11*(4*bb)-6), bb)
print("companion:", sols, sum(sols))
