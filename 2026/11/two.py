from functools import cache
from math import inf
from sys import stdin

lines = [line.split() for line in stdin]


@cache
def cnt(i, t):
    if i == len(lines):
        return int(t >= 2026)
    _, _, a, op, b, *cond = lines[i]
    do = lambda r: (
        cnt(i + 1, r + int(b))
        if op == '+'
        else cnt(i + 1, inf) - cnt(i + 1, int(a) - r - 1)
    )

    if cond:
        _, _, cmp, k = cond
        c = int(k) - (cmp == '<')
        if cmp == '<':
            return do(min(t, c)) + cnt(i + 1, max(t, c)) - cnt(i + 1, c)
        else:
            return cnt(i + 1, min(t, c)) + do(max(t, c)) - do(c)
    return do(t)


print(cnt(0, inf))
