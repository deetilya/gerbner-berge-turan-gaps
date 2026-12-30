"""Finite consistency checks for the counterexample, using only the Python stdlib.
Each anchor and each auxiliary block is compressed to one weighted vertex.
The script does not test unknown large-n thresholds and is not needed by the proof.
Run: python verify_one.py
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

if not __debug__:
    raise SystemExit("Assertions required. Run Python without -O or -OO.")


def tests():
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
            for _ in range(5):
                link(x, new(i))

    T = pins = edges = None
    start(1, 4)
    start(2, 0)
    stars(1, 4)
    start(3, 0)
    for i in range(1, 5):
        matching(i, 4)
    (x,) = start(4, 1)
    for v in matching(1, 3):
        link(x, v)
    start(5, 3)
    stars(1, 1)
    start(6, 3)
    for i in range(1, 5):
        matching(i, 1)
    x, y, z = start(7, 3)
    for v in matching(1, 1):
        link(x, v)
    special = start(8, 3)
    for a, b in combinations(special, 2):
        link(a, b)
    special = start(9, 3)
    v = new(1)
    for a in special:
        link(v, a)
    matching(1, 1)
    for t, j in [(10, 1), (11, 2)]:
        x, y, z = start(t, 3)
        a, b = new(1), new(j)
        for s in [x, y]:
            link(s, a)
        for s in [x, z]:
            link(s, b)
        for i in {1, j}:
            matching(i, 1)
    return rows


def verify(r):
    R = set(range(1, r + 1))
    L = 4 * r + 4
    rows = tests()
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
    for b, group in enumerate([range(1, 5), range(5, 9), range(9, 12)], start=1):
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
            # One-based translation of G6.base. Stars and matching
            # edges have the centre first. Rows 9-11 list the
            # common-neighbour witnesses before their separate edges.
            if not i:
                default[v] = v[1] + 1 if row == 8 else 3
            elif row in (2, 5):
                default[v] = 1 if v[1] % 6 == (0 if row == 2 else 3) else 2
            else:
                first = {3: 0, 4: 1, 6: 3, 7: 3, 9: 4, 10: 5, 11: 5}[row]
                default[v] = 1 + (v[1] - first) % 2 if v[1] >= first else 1
            for j in R - {i}:
                d = min(R - {j, t, default[v]})
                D = ("D", v, j)
                P = ("P", v, j)
                block(D, [t, d])
                block(P, [j, d])
                join(("S", b), D)
                join(D, P)
                join(P, v)
                paths[v, j] = (D, P, d)
    assert len(labels) == r + 4 + 2 * len(paths)
    assert all(u in weight for e in edges for u in e)
    forced = 0
    for (v, j), (D, P, d) in paths.items():
        b, t = codes[v[0]]
        assert {
            (a, c) for a, c in product(labels[D], labels[P]) if a != t and a != c
        } == {(d, j)}
        forced += 1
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
                assert fresh[0] == "P" and fresh[1] == old
            assert assigned[u] != assigned[v]
        assert all(len(s) == 1 for s in boundary.values())
    # For every possible graph on X with no triangle and every possible
    # common-pair pattern from condition 3, deletion and reinsertion work.
    pairs = set(combinations(range(3), 2))
    endcases = 0
    for C in [None] + sorted(pairs):
        keep = {C} if C else set()
        for size in range(3):
            for X in combinations(pairs, size):
                deleted = set(X) - keep
                assert all(e != C for e in deleted)
                assert all(len((set(X) & keep) | {e}) <= 2 for e in pairs)
                endcases += 1
    # Coefficient and sharp Lipschitz costs on the 3-coordinate cube.
    es = lambda x: sum(prod(x[:i] + x[i + 1 :]) for i in range(r))
    A = es([Q(1, 2)] * 3 + [1] * (r - 3))
    assert A == Q(r + 3, 8) > 1
    for f in product([0, 1, 2], repeat=3):
        cap = es([1 - Q(q, 4) for q in f] + [1] * (r - 3))
        for p in range(4):
            lhs = (r - 1) * sum(f) + 3 - p + p * cap
            rhs = 6 * (r - 1) + 3 * A
            assert rhs - lhs >= (3 - p) * (A - 1) + (r - 1) * (1 - Q(p, 4)) * (
                6 - sum(f)
            )
            assert (rhs == lhs) == (p == 3 and sum(f) == 6)
    order = sum(weight.values())
    edgecount = sum(weight[u] * weight[v] for u, v in edges)
    if r == 6:
        assert (
            len(pin),
            forced,
            len(labels),
            order,
            edgecount,
            patterns,
            endcases,
        ) == (117, 611, 1232, 34613, 4827023, 144, 28)
    print(
        f"r={r}, block={L}, test_vertices={len(pin)}, paths={forced}, blocks={len(labels)}, |V(F)|={order}, |E(F)|={edgecount}"
    )
    print(
        f"  {patterns} selector patterns, 11 lifts, {endcases} end cases, A={A}, second coefficient={6 * (r - 1) + 3 * A}. PASS"
    )
    return order, edgecount


if __name__ == "__main__":
    for r in [6, 7, 12]:
        verify(r)
