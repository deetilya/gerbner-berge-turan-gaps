"""Type II checks for prescribed gaps g, including shared paths, using only the Python stdlib.
Each anchor and each auxiliary block is compressed to one weighted vertex.
The script does not test unknown large-n thresholds and is not needed by the proof.
Run: python verify_gaps.py
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

if not __debug__:
    raise SystemExit("Assertions required. Run Python without -O or -OO.")


def tests(g):
    q = 3 * g
    D = q + 1
    rows = {}

    def start(t, n):
        nonlocal T, pins, edges
        T = t
        pins, edges = {}, set()
        rows[t] = pins, edges
        return [new(0) for _ in range(n)]

    def new(i):
        v = (T, len(pins))
        pins[v] = i
        return v

    def link(a, b):
        assert a != b
        edges.add(tuple(sorted((a, b))))

    def matching(i, n):
        out = []
        for _ in range(n):
            a, b = new(i), new(i)
            link(a, b)
            out += [a, b]
        return out

    def stars(i, n):
        for _ in range(n):
            x = new(i)
            for _ in range(D + 1):
                link(x, new(i))

    T = pins = edges = None
    start(1, q + 1)
    start(2, 0)
    stars(1, q + 1)
    start(3, 0)
    for i in range(1, 5):
        matching(i, q + 1)
    (x,) = start(4, 1)
    for v in matching(1, q):
        link(x, v)
    start(5, q)
    stars(1, 1)
    start(6, q)
    for i in range(1, 5):
        matching(i, 1)
    X = start(7, q)
    for v in matching(1, 1):
        link(X[0], v)
    X = start(8, q)
    v = new(1)
    for a in X[: 2 * g + 1]:
        link(v, a)
    matching(1, 1)
    if g > 1:
        X = start(9, q)
        a, b = matching(1, 1)
        for x in X[: g + 1]:
            link(a, x)
        for x in X[g + 1 : 2 * g + 2]:
            link(b, x)
    for h in range(10, 14 if g > 1 else 13):
        X = start(h, q)
        U, W = X[:g], X[g:]
        a, b = matching(1, 1)
        for x in U:
            link(a, x)
        for x in W:
            link(b, x)
        if h in (10, 11):
            v = new(h - 9)
            link(U[0], v)
            link(W[0], v)
            if h == 11:
                matching(2, 1)
        if h == 12:
            for x in W[:2]:
                link(U[0], x)
        if h == 13:
            for x in U[:2]:
                link(W[0], x)
    return rows


def verify(r, g, shared=False):
    R = set(range(1, r + 1))
    q = 3 * g
    degree = q + 1
    L = degree * r + q + 1
    rows = tests(g)
    groups = (
        [range(1, 5), range(5, 9), range(10, 13)]
        if g == 1
        else [range(1, 6), range(6, 10), range(10, 14)]
    )
    labels, default, pin, edges, weight = {}, {}, {}, set(), {}

    def join(a, b):
        assert a != b
        edges.add(frozenset((a, b)))

    def block(key, choices):
        assert key not in weight and choices and set(choices) <= R
        weight[key] = L
        labels[key] = set(choices)
        for i in R - set(choices):
            join(key, ("A", i))

    for i in R:
        block(("A", i), [i])
    block("S", [1, 2, 3])
    codes = {}
    for b, group in enumerate(groups, start=1):
        for t, code in zip(group, sorted(R - {b})):
            codes[t] = (b, code)
        block(("S", b), [b] + [codes[t][1] for t in group])
        join("S", ("S", b))
    paths = {}
    for row, (pins, E) in rows.items():
        b, t = codes[row]
        for a, c in E:
            join(a, c)
        for v, i in pins.items():
            pin[v] = i
            weight[v] = 1
            forbidden = {default[w] for w in default if frozenset((v, w)) in edges}
            default[v] = min(({1, 2} if i == 0 else {3, 4}) - forbidden)
            for j in R - {i}:
                d = min(R - {j, t, default[v]})
                key = (row, i, default[v]) if shared and i else v
                D = ("D", key, j)
                P = ("P", key, j)
                if D not in weight:
                    block(D, [t, d])
                    block(P, [j, d])
                    join(("S", b), D)
                    join(D, P)
                else:
                    assert labels[D] == {t, d} and labels[P] == {j, d}
                join(P, v)
                paths[v, j] = (D, P, d)
    distinct = len(set(paths.values()))
    assert len(labels) == r + 4 + 2 * distinct
    assert all(u in weight for e in edges for u in e)
    for (v, j), (D, P, d) in paths.items():
        b, t = codes[v[0]]
        assert {
            (a, c) for a, c in product(labels[D], labels[P]) if a != t and a != c
        } == {(d, j)}
    opts = [labels["S"]] + [labels["S", i] for i in [1, 2, 3]]
    patterns = 0
    for s, *branches in product(*opts):
        if s in branches:
            continue
        active = {a for a, (b, t) in codes.items() if t == branches[b - 1]}
        assert any(codes[a][0] == s for a in active)
        for row in active:
            pins, E = rows[row]
            assert 0 in pins.values() or any(pins[u] == pins[v] for u, v in E)
        patterns += 1
    for row in rows:
        b, t = codes[row]
        assigned = {("A", i): i for i in R}
        assigned["S"] = b
        for x in [1, 2, 3]:
            assigned["S", x] = t if x == b else x
        for (v, j), (D, P, d) in paths.items():
            assigned[D], assigned[P] = (d, j) if row == v[0] else (codes[v[0]][1], d)
        for v, label in pin.items():
            assigned[v] = default[v] if v[0] != row else (label or r + 1)
        assert set(assigned) == set(weight)
        assert all(assigned[k] in labels[k] for k in labels)
        boundary = {}
        for e in edges:
            u, v = e
            active = {w for w in e if w in pin and w[0] == row}
            if row == 1:
                assert assigned[u] != assigned[v]  # proper (r+1)-colouring
            if len(active) == 2:
                continue  # given test edges
            if active:
                (old,) = active
                (fresh,) = e - active
                boundary.setdefault(fresh, set()).add(old)
                assert fresh[0] == "P" and fresh[1] == (
                    (row, pin[old], default[old]) if shared and pin[old] else old
                )
            assert assigned[u] != assigned[v]
        for k, s in boundary.items():
            if len(s) > 1:
                assert shared and all(pin[w] != 0 and pin[w] != assigned[k] for w in s)
                assert len({(pin[w], default[w], w[0]) for w in s}) == 1
    # A full ordinary edge partitions the special set. Test 8 caps each side
    # at 2g. Test 9 excludes a pair of disjoint (g+1)-subsets.
    cuts = 0
    population = set(range(q))
    for k in range(q + 1):
        if max(k, q - k) > 2 * g or min(k, q - k) >= g + 1:
            continue
        assert sorted([k, q - k]) == [g, 2 * g]
        for side in combinations(range(q), k):
            A = set(side)
            B = population - A
            U, W = (A, B) if len(A) == g else (B, A)
            assert len(U) == g and len(W) == 2 * g
            cuts += 1
    # Exhaust occupied vertex special-neighbour sets against the marked
    # partition. Under tests 10-11 they meet only one group.
    U, W = set(range(g)), set(range(g, q))
    for mask in range(1 << q):
        seen = {i for i in range(q) if mask >> i & 1}
        forbidden = bool(U & seen and W & seen)
        if not forbidden:
            assert len(seen) <= 2 * g
            if len(seen) == 2 * g:
                assert seen == W
    # Check all projected edge choices (none, first, second) for every extra hyperedge.
    choices = 0
    for selection in product(range(3), repeat=g):
        cross = [(i, g + 2 * i + e - 1) for i, e in enumerate(selection) if e]
        assert all(u in U and w in W for u, w in cross)
        assert len({v for edge in cross for v in edge}) == 2 * len(cross)
        choices += 1
    # Enumerate all possible cross-edge subsets for g<=2, then verify the
    # stars detected by tests 12 and 13 are precisely the nonmatchings.
    if g <= 2:
        pairs = list(product(U, W))
        for mask in range(1 << len(pairs)):
            es = [edge for i, edge in enumerate(pairs) if mask >> i & 1]
            test12 = any(sum(x == u for x, y in es) >= 2 for u in U)
            test13 = any(sum(y == w for x, y in es) >= 2 for w in W)
            assert (test12 or test13) == (len({v for e in es for v in e}) < 2 * len(es))
    A = Q(r + 3, 8)
    for p in range(q + 1):
        for frac in product([Q(0), Q(1, 2), Q(1)], repeat=3):
            f = [x * degree / 2 for x in frac]
            z = [1 - x / degree for x in f] + [1] * (r - 3)
            link = sum(prod(z[:i] + z[i + 1 :]) for i in range(r))
            deficit = Q(3 * degree, 2) - sum(f)
            diff = (
                Q(3 * degree, 2) * (r - 1)
                + q * A
                - ((r - 1) * sum(f) + q - p + p * link)
            )
            assert diff >= (q - p) * (A - 1) + (r - 1) * (1 - Q(p, degree)) * deficit
            assert (diff == 0) == (deficit == 0 and p == q)
    order = sum(weight.values())
    edgecount = sum(weight[u] * weight[v] for u, v in edges)
    assert choices == 3**g
    if (r, g) == (6, 1):
        assert (order, edgecount) == ((18653, 2592628) if shared else (34613, 4827028))
    print(
        f"r={r} gap={g} shared={shared} block={L} test_vertices={len(pin)} paths={distinct} blocks={len(labels)} |V(F)|={order} |E(F)|={edgecount}"
    )
    print(
        f"  {patterns} selector patterns, {len(rows)} lifts, {cuts} oriented full-edge partitions, {choices} projections. PASS"
    )


if __name__ == "__main__":
    for share in [False, True]:
        for g in [1, 2, 3, 4]:
            verify(6, g, share)
        verify(7, 2, share)
