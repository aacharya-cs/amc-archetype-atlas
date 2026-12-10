"""Checks for the archetype logic-and-truth-teller-puzzles.
Every puzzle is solved by enumerating ALL truth assignments (or all
permutations for grid puzzles) and keeping the consistent ones.
Convention: True = knight / true statement, False = knave / false."""
from itertools import product, permutations
from fractions import Fraction
from math import comb


def sols(n, cond):
    return [t for t in product([True, False], repeat=n) if cond(t)]


def says(speaker, claim):
    # a speaker's type equals the truth value of what he says
    return speaker == claim


def self_ref(n, claim):
    """statements 1..n; claim(k, T) is statement k's content given the
    number T of true statements.  Return consistent assignments."""
    out = []
    for t in product([True, False], repeat=n):
        T = sum(t)
        if all(t[k - 1] == claim(k, T) for k in range(1, n + 1)):
            out.append(t)
    return out


def circle(n, claim):
    """All consistent assignments around a round table of n, where
    claim(left, right) is the content of every person's statement.
    Exhaustive backtracking: person i-1 is checked as soon as person i is
    seated, and the wrap-around persons at the end."""
    out = []
    t = []

    def rec(i):
        if i == n:
            if t[n - 1] == claim(t[n - 2], t[0]) and t[0] == claim(t[n - 1], t[1]):
                out.append(tuple(t))
            return
        for v in (True, False):
            t.append(v)
            if i < 2 or t[i - 1] == claim(t[i - 2], t[i]):
                rec(i + 1)
            t.pop()

    rec(0)
    return out


def fmt(t, names="ABCDEFGHIJ"):
    return " ".join(f"{names[i]}={'knight' if v else 'knave'}" for i, v in enumerate(t))


# ---------------------------------------------------------------- examples
def ex1():
    s = sols(3, lambda t: says(t[0], not t[1]) and says(t[1], t[0] == t[2])
             and says(t[2], not t[0]))
    assert len(s) == 1
    return fmt(s[0])


def ex2():
    # 5 statements; statement k: "exactly k of these statements are false"
    s = self_ref(5, lambda k, T: 5 - T == k)
    assert len(s) == 1
    return "true statements: " + str([k + 1 for k in range(5) if s[0][k]])


def ex3():
    return len(circle(10, lambda l, r: (not l) and (not r)))


def grid_ex4():
    names = "Ava Ben Cal Dee".split()
    ins = "cello drums flute harp".split()
    res = []
    for p in permutations(ins):
        d = dict(zip(names, p))
        if d["Ava"] in ("cello", "harp"):          # clue 1
            continue
        if d["Dee"] not in ("harp", "drums"):      # clue 2
            continue
        if d["Cal"] in ("harp", "flute"):          # clue 3
            continue
        if d["Ava"] == "flute" and d["Ben"] != "cello":  # clue 4
            continue
        if d["Ben"] == "cello":                    # clue 5
            continue
        res.append(d)
    return res


def ex4():
    r = grid_ex4()
    assert len(r) == 1
    return r[0]


def ex5():
    out = []
    for g in "ABCD":
        sA = g == "B"
        sB = g == "D"
        sC = g != "C"
        sD = not sB
        if sum([sA, sB, sC, sD]) == 1:
            out.append(g)
    assert len(out) == 1
    return out[0]


# ---------------------------------------------------------------- isomorphs
def iso():
    a = {}
    s = sols(2, lambda t: says(t[0], (not t[0]) and (not t[1])))
    assert len(s) == 1; a[1] = fmt(s[0])
    s = sols(2, lambda t: says(t[0], (not t[0]) or (not t[1])))
    assert len(s) == 1; a[2] = fmt(s[0])
    s = sols(2, lambda t: says(t[0], t[1]) and says(t[1], t[0] != t[1]))
    assert len(s) == 1; a[3] = fmt(s[0])
    s = sols(3, lambda t: says(t[0], sum(t) == 1) and says(t[1], sum(t) == 2)
             and says(t[2], sum(t) == 0))
    assert len(s) == 1; a[4] = fmt(s[0])
    a[5] = len(self_ref(8, lambda k, T: T == k))
    s = self_ref(10, lambda k, T: 10 - T >= k)
    assert len(s) == 1; a[6] = 10 - sum(s[0])
    a[7] = len(self_ref(6, lambda k, T: T <= k))
    # round tables: claim about the LEFT neighbour
    s = circle(100, None) if False else None
    # 100 people: "my left neighbour is a knave": t[i] == not t[i-1]
    # enumerate by the first person's type (the rest is forced) -- exhaustive
    def forced_left(n):
        good = []
        for first in (True, False):
            t = [first]
            for i in range(1, n):
                t.append(not t[i - 1])
            if t[0] == (not t[-1]):
                good.append(t)
        return good
    g = forced_left(100)
    assert len({sum(x) for x in g}) == 1
    a[8] = sum(g[0])
    a[9] = len(forced_left(101))
    a[10] = min(sum(t) for t in circle(12, lambda l, r: (not l) and (not r)))
    a[11] = len(circle(9, lambda l, r: (not l) and (not r)))
    # line of 8: "everyone to my right is a knave" (vacuously true for the last)
    s = sols(8, lambda t: all(t[i] == all(not x for x in t[i + 1:]) for i in range(8)))
    assert len(s) == 1; a[12] = sum(s[0])
    s = sols(10, lambda t: all(t[i] == any(not x for x in t[i + 1:]) for i in range(10)))
    assert len(s) == 1; a[13] = sum(s[0])
    s = sols(20, lambda t: all(t[i] == ((sum(t) - t[i]) < 19 / 2) for i in range(20)))
    ks = {sum(x) for x in s}
    assert len(ks) == 1; a[14] = ks.pop()
    # grid: Ana, Bo, Cy; houses red/blue/green; pets cat/dog/fish
    res = []
    for col in permutations(["red", "blue", "green"]):
        for pet in permutations(["cat", "dog", "fish"]):
            H = dict(zip("Ana Bo Cy".split(), col))
            P = dict(zip("Ana Bo Cy".split(), pet))
            dog = [x for x in P if P[x] == "dog"][0]
            if H[dog] != "red":
                continue
            if H["Ana"] != "blue":
                continue
            cat = [x for x in P if P[x] == "cat"][0]
            if H[cat] == "blue":
                continue
            if H["Cy"] == "red":
                continue
            res.append((H, P))
    fish = {[x for x in P if P[x] == "fish"][0] for H, P in res}
    assert len(fish) == 1; a[15] = fish.pop()
    # exactly one liar among four; one culprit
    out = []
    for g in "ABCD":
        st = [g == "C", g != "B", g == "D"]
        st.append(not st[2])
        if sum(st) == 3:
            out.append(g)
    assert len(out) == 1; a[16] = out[0]
    # A: "B says that he is a knave."  Nobody can say "I am a knave".
    can_say_im_knave = [b for b in (True, False) if says(b, not b)]
    assert can_say_im_knave == []
    s = sols(2, lambda t: says(t[0], False))  # A's claim is false in every world
    assert {x[0] for x in s} == {False}
    a[17] = "A is a knave; B undetermined"
    # lion lies Mon, Tue, Wed; statement: "I lied yesterday and I will lie tomorrow"
    days = "Mon Tue Wed Thu Fri Sat Sun".split()
    lies = {"Mon", "Tue", "Wed"}
    ok = []
    for i, d in enumerate(days):
        claim = days[i - 1] in lies and days[(i + 1) % 7] in lies
        truthful = d not in lies
        if truthful == claim:
            ok.append(d)
    a[18] = len(ok)
    s = sols(3, lambda t: t[0] == (not t[1]) and t[1] == (not t[2])
             and t[2] == ((not t[0]) and (not t[1])))
    assert len(s) == 1
    a[19] = "true: " + str([i + 1 for i in range(3) if s[0][i]])
    a[20] = len(circle(6, lambda l, r: (l + r) == 1))
    a[21] = sum(1 for t in product("KN", repeat=5) if "NN" not in "".join(t))
    a[22] = Fraction(comb(5, 2), 2 ** 5)
    s = sols(5, lambda t: all(t[k] == ((5 - sum(t)) == k + 1) for k in range(5)))
    assert len(s) == 1; a[23] = 5 - sum(s[0])
    # 3x3 grid, each says "at least one of my orthogonal neighbours is a knave"
    cells = [(r, c) for r in range(3) for c in range(3)]
    def nb(r, c):
        return [(r + dr, c + dc) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
                if 0 <= r + dr < 3 and 0 <= c + dc < 3]
    cnt = 0
    for t in product([True, False], repeat=9):
        T = dict(zip(cells, t))
        if all(T[x] == any(not T[y] for y in nb(*x)) for x in cells):
            cnt += 1
    a[24] = cnt
    # race order puzzle
    cnt = 0
    for p in permutations("ABCD"):
        pos = {x: i for i, x in enumerate(p)}
        if pos["A"] == 0: continue
        if pos["B"] != pos["C"] + 1: continue
        if not pos["D"] < pos["A"]: continue
        if pos["C"] == 3: continue
        cnt += 1
    a[25] = cnt
    a[26] = len(self_ref(10, lambda k, T: T >= k))
    a[27] = len(self_ref(6, lambda k, T: (6 - T) % k == 0))
    s = circle(30, lambda l, r: (not l) or (not r))
    a[28] = max(sum(t) for t in s)
    # A: "Exactly one of B and C is a knave."
    # B is then asked "Are A and C of the same type?"
    answers = set()
    for t in sols(3, lambda t: says(t[0], (t[1] != t[2]))):
        truth = (t[0] == t[2])
        reply = truth if t[1] else (not truth)
        answers.add("yes" if reply else "no")
    assert len(answers) == 1; a[29] = answers.pop()
    a[30] = len(circle(12, lambda l, r: l != r))
    return a


if __name__ == "__main__":
    print("ex 1:", ex1())
    print("ex 2:", ex2())
    print("ex 3:", ex3())
    print("ex 4:", ex4())
    print("ex 5:", ex5())
    a = iso()
    for k in sorted(a):
        print(f"iso {k}:", a[k])
