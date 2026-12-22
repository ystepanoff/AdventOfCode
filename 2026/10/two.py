import sys

dirs = [1, -1, 1j, -1j]

total = 1
for blk in sys.stdin.read().strip().split("\n\n"):
    G = {
        complex(x, y): c
        for y, row in enumerate(blk.splitlines())
        for x, c in enumerate(row)
        if c != '#'
    }

    idx = {z: i for i, z in enumerate(G)}

    R = ''.join(chr(idx[z]) for z, c in G.items() if c == '@')
    S = ''.join(chr(idx[z]) for z, c in G.items() if c == 'S')

    T = [
        tuple(idx.get(z + dir, idx[z]) for z in G)
        for dir in dirs
    ]

    q, d = [R], {R: 0}
    for u in q:
        if u == S:
            break
        for t in T:
            v = u.translate(t)
            if v not in d:
                q.append(v)
                d[v] = d[u] + 1

    total *= d[S]
    print(d[S], flush=True)

print(total)
