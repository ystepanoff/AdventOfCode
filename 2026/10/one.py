import sys

dirs = [1, -1, 1j, -1j]

total = 1
for blk in sys.stdin.read().strip().split("\n\n"):
    G = {
        complex(x, y): c
        for y, row in enumerate(blk.splitlines())
        for x, c in enumerate(row)
    }

    R = {z for z, c in G.items() if c == '@'}
    S = {z for z, c in G.items() if c == 'S'}

    t = 0
    for r in R:
        q, d, seen = [r], {r: 0}, {r}
        for u in q:
            for dir in dirs:
                v = u + dir
                if G.get(v, '#') in ".S" and v not in seen:
                    q.append(v)
                    d[v] = d[u] + 1
                    seen.add(v)
        t += min(d[s] for s in S if s in d)
    total *= t
print(total)
