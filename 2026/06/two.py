from collections import defaultdict
from sys import stdin

G = defaultdict(set)
for line in stdin:
    u, *vs = map(int, line.replace("-", ",").split(","))
    for v in vs:
        G[u].add(v)
        G[v].add(u)

q = [2026]
d = [0] * (max(G) + 1)
seen = set(q)
for u in q:
    for v in G[u]:
        if v not in seen:
            d[v] = d[u] + 1
            q.append(v)
            seen.add(v)

for x in range(47 - d[1], 47 + d[1] + 1):
    for y in range(30 - d[1], 30 + d[1] + 1):
        if (
            abs(x - 47) + abs(y - 30) == d[1]
            and abs(x - 29) + abs(y - 59) == d[2]
            and abs(x - 56) + abs(y - 35) == d[3]
        ):
            print(x, y, sep=",")
