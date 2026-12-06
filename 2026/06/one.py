from collections import defaultdict
from sys import stdin

G = defaultdict(set)
for line in stdin:
    u, *vs = map(int, line.replace("-", ",").split(","))
    for v in vs:
        G[u].add(v)
        G[v].add(u)

deg = {u: len(vs) for u, vs in G.items()}
q = [u for u, d in deg.items() if d == 2]
d = [0] * (max(G) + 1)
seen = set(q)
for u in q:
    for v in G[u]:
        if v not in seen:
            d[v] = d[u] + 1
            q.append(v)
            seen.add(v)

print(max(q, key=d.__getitem__))
