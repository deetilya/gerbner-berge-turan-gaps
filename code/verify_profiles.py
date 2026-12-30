"""Exhaust normalized endpoint pairs. Here d is the grid denominator, not the gap.
A pair is admissible if fewer than k-2 parts FORCE common neighbours.
All tests use integers. This is a diagnostic, not used in the proof."""

from fractions import Fraction as Q
from itertools import product
from math import comb, prod

if not __debug__:
    raise SystemExit("Assertions required. Run Python without -O or -OO.")

for r in [5, 6]:
    k = r
    for d in [1, 2]:
        v = list(product(range(d + 1), repeat=r))
        a = comb(r - 1, k - 1) * d**r
        b = comb(r - 1, k - 2)
        c = comb(r - 2, k - 2)
        links = {x: d * sum(prod(x[:i] + x[i + 1 :]) for i in range(r)) for x in v}
        slack = {x: a + b * prod(x) - links[x] for x in v}
        eligible = good = allpairs = 0
        lo = hi = both = None
        for x, y in product(v, repeat=2):
            allpairs += 1
            if sum(i + j > d for i, j in zip(x, y)) >= k - 2:
                continue
            eligible += 1
            m = max(slack[x], slack[y])
            assert 2 * m >= c * d**r and min(slack[x], slack[y]) >= 0
            if lo is None or m < lo:
                lo = m
            q = min(links[x], links[y])
            if hi is None or q > hi:
                hi = q
            if q >= a:
                good += 1
                if both is None or m < both:
                    both = m
        if r == 6 and d == 2:
            assert (
                eligible == 478224 and Q(lo, d**r) == Q(1, 2) and Q(hi, d**r) == Q(9, 8)
            )
        print(
            f"r=k={r} denominator={d}: pairs={allpairs} admissible={eligible} min_max_slack={Q(lo, d**r)} max_min_link={Q(hi, d**r)} both_links_ge_baseline={good} min_max_slack_if_both={Q(both, d**r) if good else '-'}"
        )
