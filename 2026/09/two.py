import sys

G = {
    i + 1j * j: ch
    for i, line in enumerate(sys.stdin.read().splitlines())
    for j, ch in enumerate(line)
}

D = {
    '#': set(),
    '|': {-1, 1},
    '-': {-1j, 1j},
    'F': {1, 1j},
    '7': {1, -1j},
    'L': {-1, 1j},
    'J': {-1, -1j},
}
Dinv = {frozenset(d): ch for ch, d in D.items()}

dirs = {-1, 1, -1j, 1j}
N = sum(ch != '#' for ch in G.values())


def follow(a, d):
    b, ln = a + d, 2
    while G[b] != '.':
        d, = D[G[b]] - {-d}
        b += d
        ln += 1
    return b, ln


while True:
    ch = False
    for a in G:
        if G[a] != '.':
            continue
        yes, no = set(), set()
        for d in dirs:
            b = G.get(a + d, '#')
            if b == '.':
                continue
            if -d in D[b]:
                yes.add(d)
            else:
                no.add(d)
        if len(yes) == 1:
            d, = yes
            b, ln = follow(a, d)
            if b - a in dirs and ln < N:
                no.add(b - a)
        if len(yes) == 2:
            G[a] = Dinv[frozenset(yes)]
        elif len(no) == 2:
            G[a] = Dinv[frozenset(dirs - no)]
        else:
            continue
        ch = True
    if not ch:
        break

cost = dict(zip('|-F7LJ', [2, 3, 5, 7, 11, 13]))

print(sum(
    cost.get(ch, 0) * (1 + int(a.real) + 1000 * int(a.imag))
    for a, ch in G.items()
))
