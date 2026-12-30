"""Independent compressed F6 and host tests. Alternative proper default colours give an independent reconstruction."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations as choose
from itertools import product
from math import comb, prod

if not __debug__:
    raise SystemExit("Assertions required. Run Python without -O or -OO.")

# One digit per vertex: 0 is special. Explicit default proper 3-colours.
rows = [
    ("0000", "1111", []),
    (
        "1" * 24,
        "122222" * 4,
        [(i, i + k) for i in range(0, 24, 6) for k in range(1, 6)],
    ),
    (
        "1" * 8 + "2" * 8 + "3" * 8 + "4" * 8,
        "12" * 16,
        [(i, i + 1) for i in range(0, 32, 2)],
    ),
    ("0111111", "3121212", [(0, i) for i in range(1, 7)] + [(1, 2), (3, 4), (5, 6)]),
    ("000111111", "111122222", [(3, i) for i in range(4, 9)]),
    ("00011223344", "11112121212", [(3, 4), (5, 6), (7, 8), (9, 10)]),
    ("00011", "31112", [(0, 3), (0, 4), (3, 4)]),
    ("000", "123", [(0, 1), (0, 2), (1, 2)]),
    ("000111", "111212", [(0, 3), (1, 3), (2, 3), (4, 5)]),
    ("0001111", "1112212", [(0, 3), (1, 3), (0, 4), (2, 4), (5, 6)]),
    ("000121122", "111221212", [(0, 3), (1, 3), (0, 4), (2, 4), (5, 6), (7, 8)]),
]


# Try every way of spending X positions on the pins, up to symmetry in X.
def allowed(pin, edges, X):
    N = [set() for _ in pin]
    for a, b in edges:
        N[a].add(b)
        N[b].add(a)
    occupied = set()
    for a, b in edges:
        if a in X or b in X or pin[a] != pin[b]:
            continue
        occupied.add(pin[a])
        if X & N[a] & N[b]:
            return False
    if len(occupied) > 3 or all(b in N[a] for a, b in choose(X, 2)) and len(X) == 3:
        return False
    pairs = set()
    for i, l in enumerate(pin):
        if i in X:
            continue
        if sum(j not in X and pin[j] == l for j in N[i]) > 4:
            return False
        if l in occupied:
            pairs.update(choose(sorted(X & N[i]), 2))
    return len(pairs) <= 1


R = set(range(1, 7))
A = {i: i - 1 for i in R}
S = 6
B = {i: 6 + i for i in (1, 2, 3)}
branch = [
    (1, 2),
    (1, 3),
    (1, 4),
    (1, 5),
    (2, 1),
    (2, 3),
    (2, 4),
    (2, 5),
    (3, 1),
    (3, 2),
    (3, 4),
]
N = [set() for _ in range(10)]


def join(v, w):
    assert v != w and w not in N[v]
    N[v].add(w)
    N[w].add(v)


def node(palette):
    i = len(N)
    N.append(set())
    for j in R - palette:
        join(i, A[j])
    return i


for a, b in choose(A.values(), 2):
    join(a, b)
for j in [4, 5, 6]:
    join(S, A[j])
for b, branch_vertex in B.items():
    join(S, branch_vertex)
    for j in R - ({b} | {t for k, t in branch if b == k}):
        join(branch_vertex, A[j])
old, paths, cases = {}, [], []
for h, (pins, col, E) in enumerate(rows):
    assert len(pins) == len(col) and all(col[a] != col[b] for a, b in E)
    X = {a for a, p in enumerate(pins) if p == "0"}
    tries = [
        X.union(t)
        for k in range(4 - len(X))
        for t in choose(set(range(len(pins))) - X, k)
    ]
    assert not any(allowed(pins, E, T) for T in tries)
    cases.append(len(tries))
    b, t = branch[h]
    V = [node(R) for _ in pins]
    for a, z in E:
        join(V[a], V[z])
    for v, i, c in zip(V, map(int, pins), map(int, col)):
        old[v] = h, i, c
        for j in R - {i}:
            l = min(R - {j, t, c})
            u, w = node({t, l}), node({j, l})
            join(B[b], u)
            join(u, w)
            join(w, v)
            paths.append((h, u, w, l, j, t))
wt = [1 if v in old else 28 for v in range(len(N))]
M = sum(wt[a] * wt[b] for a, T in enumerate(N) for b in T if a < b)
assert (len(N), len(paths), sum(wt), M, sum(cases)) == (1349, 611, 34613, 4827023, 7843)
print(
    "F6 compressed:",
    len(N),
    "vertices;",
    len(paths),
    "paths;",
    sum(wt),
    "vertices and",
    M,
    "edges expanded",
)
print(
    "Admissible X-slot allocations attempted per row:",
    cases,
    "total",
    sum(cases),
    "survivors 0",
)
# Six colours: normalize the anchor K6, branch on all four selector colours.
# Propagate singleton domains on raw graph edges without invoking the path lemma.
fixed = {v: i for i, v in A.items()}
D = [R - {fixed[w] for w in T if w in fixed} for T in N]


def conflict(seed):
    domains = D.copy()
    todo = list(seed)
    for v in seed:
        domains[v] = {seed[v]}
    while todo:
        v = todo.pop()
        for w in N[v]:
            if domains[w].isdisjoint(domains[v]):
                continue
            domains[w] = domains[w] - domains[v]
            if not domains[w]:
                return True
            if len(domains[w]) == 1:
                todo.append(w)
    return False


hist = Counter()
for x, y, z, w in product(R, repeat=4):
    g = {S: x, B[1]: y, B[2]: z, B[3]: w}
    if any(g[v] not in D[v] for v in g) or x in (y, z, w):
        continue
    assert conflict(g)
    hist[1 + branch.index((x, g[B[x]]))] += 1
assert len(hist) == 11 and sum(hist.values()) == 144
print("6-colour selector branches refuted:", sum(hist.values()), sorted(hist.items()))
for h, (b, t) in enumerate(branch):
    target = {v for v in old if old[v][0] == h}
    g = dict(fixed)
    g[S] = b
    for k, branch_vertex in B.items():
        g[branch_vertex] = k if k != b else t
    for v, (k, p, c) in old.items():
        g[v] = c if k != h else (p or 7)
    for k, u, w, l, j, t0 in paths:
        g[u], g[w] = (l, j) if h == k else (t0, l)
    for v, T in enumerate(N):
        if v not in target:
            assert len(T & target) <= 1
        for z in T:
            if h == 0 or v not in target or z not in target:
                assert g[v] != g[z]
print("11 lifts passed, including a proper 7-colouring on all edges. chi=7.")
# General version, testing every full split, every individual neighbour mask,
# all projected choices in the common T core and all possible cross matchings.
for d in [1, 2, 3]:
    q = 3 * d
    U, W = set(range(d)), set(range(d, q))
    cuts = 0
    for mask in range(1 << q):
        L = {i for i in range(q) if mask >> i & 1}
        H = (U | W) - L
        if max(len(L), len(H)) > 2 * d or (d >= 2 and min(len(L), len(H)) >= d + 1):
            continue
        a, b = sorted((L, H), key=len)
        assert (len(a), len(b)) == (d, 2 * d)
        if all(not (s & U and s & W) for s in [L, H]):
            assert a == U and b == W
        cuts += 1
    ok = set()
    for f in product([-1] + sorted(W), repeat=d):
        pairs = frozenset((u, w) for u, w in enumerate(f) if w != -1)
        if len({w for u, w in pairs}) != len(pairs):
            continue
        ok.add(pairs)
        adj = [(U if x in U else W) - {x} for x in range(q)]
        for u, w in pairs:
            adj[u].add(w)
            adj[w].add(u)
        for u, w in pairs:
            assert not adj[u] & adj[w]
    for f in product(range(3), repeat=d):
        assert frozenset((u, d + 2 * u + k - 1) for u, k in enumerate(f) if k) in ok
    assert len(ok) == {1: 3, 2: 21, 3: 229}[d]
    print(
        "gap",
        d,
        ":",
        cuts,
        "oriented splits,",
        len(ok),
        "matchings,",
        3**d,
        "projections passed",
    )


# Rational checks on a sample choice of tolerances for the comparison.
# The example has six ordinary parts of size 10 and three added vertices.
# These tolerances are illustrative. They do not set an asymptotic threshold.
def es(t, u):
    return sum(prod(z) for z in choose(u, t))


b = [Q(1, 2)] * 3 + [1] * 3
assert es(5, b) == Q(9, 8) and es(4, b[:-1]) == 1
assert (
    10**6
    + 3 * es(5, [5] * 3 + [10] * 3)
    + es(4, [5] * 3 + [10] * 3)
    + 1
    - 10**3 * 11**3
) == 47751
eta = Q(1, 10**8)
kappa = eta / 10
sigma = eta / (1000 * (34613 + 1))
assert (Q(19, 20) + 5 * kappa) * (1 + sigma) ** 4 + 343 * sigma**2 < Q(24, 25)
assert (1 - sigma) ** 5 > Q(99, 100)
assert (6 + 84 * eta / (1 + eta)) * (1 + eta) < 7
assert (1 + eta) ** 5 <= 1 + 31 * eta < 2
assert sum(comb(6, t) for t in range(2, 7)) == 57
cost = 57 + 3 * 7**4 + 3 * 7 * 7**3 + 7**2 * 7**2
assert cost == 16864
err = (34 * 31 + 2 * (420 + 70)) * eta + 17000 * eta
assert err < Q(1, 1000)
print("Local example surplus 47751. Finite comparison error <=", err, "< 1/1000.")
