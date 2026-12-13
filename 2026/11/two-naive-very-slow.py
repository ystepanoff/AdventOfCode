from operator import lt, gt
from sys import stdin

conds = {'<': lt, '>': gt}
lines = [line.rstrip() for line in stdin]

S = {2026}
for i, line in enumerate(lines[::-1]):
    _, _, lop, op, rop, *cond = line.split()
    T = set()
    match lop, op, rop:
        case 'acc', '+', x:
            T = {y - int(x) for y in S}
        case x, '-', y:
            T = {int(x) - y for y in S}
    if cond:
        _, _, cmp, k = cond
        g, k = conds[cmp], int(k)
        T = {x for x in S if not g(x, k)} | {x for x in T if g(x, k)}
    S = T
    print(i, len(S), flush=True)
print(len(S))

