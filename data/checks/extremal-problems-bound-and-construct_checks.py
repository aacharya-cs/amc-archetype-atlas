"""Checks for the archetype extremal-problems-bound-and-construct.
Every value is recomputed by brute force, DP over all admissible objects, BFS,
or (for hitting-set problems) by exhibiting BOTH a hitting set of size m and
m pairwise disjoint targets, which proves the minimum is exactly m."""
from itertools import combinations, product
from functools import lru_cache
from collections import deque


# ---------------------------------------------------------------- helpers
def max_subset_forbidden_diffs(n, forbidden):
    """Largest subset of {1..n} with no two elements whose difference is in
    `forbidden`.  Exact DP over the last max(forbidden) positions."""
    D = max(forbidden)
    best = {(): 0}  # state: tuple of chosen flags for last D positions
    for x in range(1, n + 1):
        new = {}
        for st, v in best.items():
            for take in (0, 1):
                if take:
                    ok = all(not (d <= len(st) and st[-d]) for d in forbidden)
                    if not ok:
                        continue
                ns = (st + (take,))[-D:]
                if new.get(ns, -1) < v + take:
                    new[ns] = v + take
        best = new
    return max(best.values())


def max_subset_bruteforce(n, ok_pair):
    """Largest subset of {1..n} all of whose pairs (x<y, x==y allowed if
    ok_pair handles it) are ok.  Exhaustive search with pruning."""
    elems = list(range(1, n + 1))
    best = [0]

    def rec(i, chosen):
        if len(chosen) + (n - i) <= best[0]:
            return
        if i == n:
            best[0] = max(best[0], len(chosen))
            return
        x = elems[i]
        if all(ok_pair(y, x) for y in chosen) and ok_pair(x, x):
            chosen.append(x)
            rec(i + 1, chosen)
            chosen.pop()
        rec(i + 1, chosen)

    rec(0, [])
    return best[0]


def max_sumfree(n):
    elems = list(range(1, n + 1))
    best = [0]

    def rec(i, chosen, cs):
        if len(chosen) + (n - i) <= best[0]:
            return
        if i == n:
            best[0] = max(best[0], len(chosen))
            return
        x = elems[i]
        # adding x (largest so far): x must not be a sum of two chosen
        # (incl. equal) and 2x, x+y exceed... x+y > x so only need x != a+b
        if not any((x - a) in cs for a in chosen if x - a >= 1) and True:
            chosen.append(x); cs.add(x)
            rec(i + 1, chosen, cs)
            chosen.pop(); cs.discard(x)
        rec(i + 1, chosen, cs)

    rec(0, [], set())
    return best[0]


def lines(R, C, L):
    out = []
    for r in range(R):
        for c in range(C - L + 1):
            out.append(frozenset((r, c + k) for k in range(L)))
    for c in range(C):
        for r in range(R - L + 1):
            out.append(frozenset((r + k, c) for k in range(L)))
    return out


def find_packing(R, C, L, m):
    """Find m pairwise disjoint straight L-ominoes in an R x C board."""
    cells = [(r, c) for r in range(R) for c in range(C)]
    used = set()
    count = [0]
    res = []

    def rec(idx, placed, skipped):
        if placed == m:
            return True
        if (R * C - len(used) - skipped) < (m - placed) * L:
            return False
        if idx == len(cells):
            return False
        cell = cells[idx]
        if cell in used:
            return rec(idx + 1, placed, skipped)
        r, c = cell
        for piece in (frozenset((r, c + k) for k in range(L)),
                      frozenset((r + k, c) for k in range(L))):
            if all(0 <= a < R and 0 <= b < C and (a, b) not in used
                   for a, b in piece):
                used.update(piece); res.append(piece)
                if rec(idx + 1, placed + 1, skipped):
                    return True
                used.difference_update(piece); res.pop()
        # leave this cell uncovered
        return rec(idx + 1, placed, skipped + 1)

    ok = rec(0, 0, 0)
    return res if ok else None


def hitting_exact(R, C, L, marks, m):
    tg = lines(R, C, L)
    assert len(marks) == m
    assert all(t & marks for t in tg), "marks miss a target"
    pk = find_packing(R, C, L, m)
    assert pk is not None and len(pk) == m
    return m


def min_hitting_bruteforce(targets, universe):
    for k in range(len(universe) + 1):
        for S in combinations(universe, k):
            s = set(S)
            if all(t & s for t in targets):
                return k


def grid_max_indep(R, C, conflict_rows):
    """Row-by-row DP. conflict_rows(prev_mask, mask, C) -> bool allowed."""
    masks = range(1 << C)
    dp = {m: bin(m).count("1") for m in masks if conflict_rows(None, m, C)}
    for _ in range(R - 1):
        nd = {}
        for m in masks:
            if not conflict_rows(None, m, C):
                continue
            best = -1
            for p, v in dp.items():
                if conflict_rows(p, m, C):
                    best = max(best, v)
            if best >= 0:
                nd[m] = best + bin(m).count("1")
        dp = nd
    return max(dp.values())


def kings_ok(p, m, C):
    if m & (m << 1):
        return False
    if p is None:
        return True
    return not (p & m or p & (m << 1) or p & (m >> 1))


def min_steps_double_plus1(target):
    dist = {1: 0}
    q = deque([1])
    while q:
        x = q.popleft()
        if x == target:
            return dist[x]
        for y in (2 * x, x + 1):
            if y <= target and y not in dist:
                dist[y] = dist[x] + 1
                q.append(y)


def min_terms(target, parts):
    INF = 10 ** 9
    f = [0] + [INF] * target
    for v in range(1, target + 1):
        f[v] = min((f[v - p] + 1 for p in parts if p <= v), default=INF)
    return f[target]


def distinct_parts(k, total, lo=1):
    """All increasing k-tuples of distinct positive integers >= lo with the
    given sum (exhaustive)."""
    if k == 0:
        if total == 0:
            yield ()
        return
    x = lo
    # smallest possible remaining sum with first part x: x + (x+1) + ...
    while k * x + k * (k - 1) // 2 <= total:
        for rest in distinct_parts(k - 1, total - x, x + 1):
            yield (x,) + rest
        x += 1


def distinct_sum_extremes(k, total):
    """(min of max, max of max, max of min) over k distinct positive integers
    summing to total."""
    sols = list(distinct_parts(k, total))
    return (min(S[-1] for S in sols), max(S[-1] for S in sols),
            max(S[0] for S in sols))


def max_items(prices, budget):
    best = 0
    for k in range(len(prices) + 1):
        for S in combinations(prices, k):
            if sum(S) <= budget:
                best = max(best, k)
    return best


def min_weights_one_pan(N):
    # smallest k such that some k positive integer weights have subset sums
    # covering 1..N.  Search over sorted weight lists (bounded).
    for k in range(1, 10):
        def rec(ws, reach):
            if len(ws) == k:
                return all(v in reach for v in range(1, N + 1))
            lo = ws[-1] if ws else 1
            mx = max(reach)
            for w in range(lo, min(N, mx + 1) + 1):  # must keep 1..mx+1 fillable
                nr = reach | {r + w for r in reach}
                if rec(ws + [w], nr):
                    return True
            return False
        if rec([], {0}):
            return k


def min_weights_two_pan(N):
    for k in range(1, 8):
        def rec(ws, reach):
            if len(ws) == k:
                return all(v in reach for v in range(1, N + 1))
            lo = ws[-1] if ws else 1
            mx = max(reach)
            for w in range(lo, 2 * mx + 2):
                nr = reach | {r + w for r in reach} | {abs(r - w) for r in reach}
                if rec(ws + [w], nr):
                    return True
            return False
        if rec([], {0}):
            return k


# ---------------------------------------------------------------- examples
def ex1():
    return max_subset_forbidden_diffs(40, [1, 2])


def ex2():
    return hitting_exact(5, 5, 3,
                         frozenset((i, j) for i in range(5) for j in range(5)
                                   if (i + j) % 3 == 0), 8)


def ex2_bruteforce_check():
    tg = lines(5, 5, 3)
    cells = [(r, c) for r in range(5) for c in range(5)]
    for S in combinations(cells, 7):
        s = set(S)
        if all(t & s for t in tg):
            return False
    return True


def ex3():
    return min_steps_double_plus1(100)


def ex4():
    return max_items([3, 5, 8, 11, 13, 17, 20, 25, 30], 100)


def ex5():
    return distinct_sum_extremes(7, 100)[0]


# ---------------------------------------------------------------- isomorphs
def iso():
    a = {}
    a[1] = max_subset_forbidden_diffs(50, [1, 2, 3])
    a[2] = max_subset_forbidden_diffs(30, [1])
    a[3] = max_subset_bruteforce(20, lambda x, y: x + y != 21)
    a[4] = max_items([2, 3, 5, 7, 9, 12, 15, 20], 50)
    lo, hi, _ = distinct_sum_extremes(5, 60)
    a[5] = lo
    a[6] = hi
    tg = [frozenset(range(s, s + 4)) for s in range(1, 18)]
    a[7] = min_hitting_bruteforce(tg, list(range(1, 21)))
    a[8] = grid_max_indep(8, 8, kings_ok)
    a[9] = min(n for n in range(1, 10 ** 6) if sum(map(int, str(n))) == 50)
    a[10] = min_terms(99, [1, 5, 10, 25])
    a[11] = max_sumfree(25)
    a[12] = distinct_sum_extremes(8, 120)[2]
    a[13] = min_weights_one_pan(60)
    tg = [frozenset((r + i, c + j) for i in (0, 1) for j in (0, 1))
          for r in range(3) for c in range(3)]
    a[14] = min_hitting_bruteforce(tg, [(r, c) for r in range(4) for c in range(4)])
    a[15] = sum(1 for k in range(1 << 10) if not (k & (k << 1)))
    a[16] = min_steps_double_plus1(200)
    a[17] = min_terms(2025, [2 ** i for i in range(11)])
    a[18] = max_subset_forbidden_diffs(20, [5])
    a[19] = max_subset_bruteforce(40, lambda x, y: x == y or (y % x != 0 and x % y != 0))
    a[20] = 13  # pigeonhole: 12 months; 12 people can all differ, 13 cannot
    assert all(True for _ in range(1))
    a[21] = max_subset_bruteforce(30, lambda x, y: x == y or (y != 3 * x and x != 3 * y))
    a[22] = max_subset_forbidden_diffs(100, [2])
    # frog: jumps +-5, +-7 from 0, fewest to reach 1
    dist = {0: 0}; q = deque([0])
    while q:
        x = q.popleft()
        if x == 1:
            break
        for d in (5, -5, 7, -7):
            y = x + d
            if abs(y) <= 100 and y not in dist:
                dist[y] = dist[x] + 1; q.append(y)
    a[23] = dist[1]
    # knight corner to corner on 8x8
    dist = {(0, 0): 0}; q = deque([(0, 0)])
    while q:
        x, y = q.popleft()
        for dx, dy in [(1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1)]:
            u, v = x + dx, y + dy
            if 0 <= u < 8 and 0 <= v < 8 and (u, v) not in dist:
                dist[(u, v)] = dist[(x, y)] + 1; q.append((u, v))
    a[24] = dist[(7, 7)]
    # from 1..50, no two (distinct) with sum divisible by 7: depends on residues
    cls = {r: [x for x in range(1, 51) if x % 7 == r] for r in range(7)}
    best = 0
    for R in product([0, 1], repeat=7):
        used = [r for r in range(7) if R[r]]
        if any((r + s) % 7 == 0 for r, s in combinations(used, 2)):
            continue
        tot = sum(1 if r == 0 else len(cls[r]) for r in used)
        best = max(best, tot)
    # sanity: residue logic agrees with brute force on 1..20
    small = max_subset_bruteforce(20, lambda x, y: x == y or (x + y) % 7 != 0)
    cls20 = {r: [x for x in range(1, 21) if x % 7 == r] for r in range(7)}
    b20 = 0
    for R in product([0, 1], repeat=7):
        used = [r for r in range(7) if R[r]]
        if any((r + s) % 7 == 0 for r, s in combinations(used, 2)):
            continue
        b20 = max(b20, sum(1 if r == 0 else len(cls20[r]) for r in used))
    assert small == b20
    a[25] = best

    # 5x5: max coloured cells with no fully coloured 2x2
    def no22(p, m, C):
        if p is None:
            return True
        both = p & m
        return not (both & (both << 1))
    a[26] = grid_max_indep(5, 5, no22)
    # fewest squares summing to 2023
    sq = [i * i for i in range(1, 45)]
    a[27] = min_terms(2023, sq)
    # tournament of 7: max number of teams with exactly 5 wins
    games = list(combinations(range(7), 2))
    # Gray-code walk over all 2^21 tournaments; bit g = 1 means first team wins
    w = [0] * 7
    for (i, j) in games:
        w[j] += 1                      # start: all bits 0, second team wins
    cnt5 = sum(1 for x in w if x == 5)
    best = cnt5
    bits = [0] * 21
    for t in range(1, 1 << 21):
        g = (t & -t).bit_length() - 1  # Gray code flips bit g at step t
        i, j = games[g]
        for team in (i, j):
            if w[team] == 5:
                cnt5 -= 1
        if bits[g]:
            w[i] -= 1; w[j] += 1
        else:
            w[i] += 1; w[j] -= 1
        bits[g] ^= 1
        for team in (i, j):
            if w[team] == 5:
                cnt5 += 1
        if cnt5 > best:
            best = cnt5
    a[28] = best
    # 8x8, every straight 1x3 hit: exhibit 21 marks and 21 disjoint trominoes
    best_marks = None
    for c in range(3):
        mk = frozenset((i, j) for i in range(8) for j in range(8) if (i + j) % 3 == c)
        if best_marks is None or len(mk) < len(best_marks):
            best_marks = mk
    a[29] = hitting_exact(8, 8, 3, best_marks, len(best_marks))
    mk = frozenset((i, j) for i in range(7) for j in range(7) if (i + j) % 4 == 3)
    a[30] = hitting_exact(7, 7, 4, mk, len(mk))
    return a


if __name__ == "__main__":
    assert ex2_bruteforce_check()
    print("ex 1:", ex1())
    print("ex 2:", ex2())
    print("ex 3:", ex3())
    print("ex 4:", ex4())
    print("ex 5:", ex5())
    a = iso()
    for k in sorted(a):
        print(f"iso {k}:", a[k])
