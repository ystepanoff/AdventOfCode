import re
import sys

F, B, C = {}, {}, {} 
 
for line in sys.stdin:
    u, desc = line.split(" ", 1)
    if 'is at' in desc:
        x, y = map(int, re.search(r"(\d+),(\d+)", desc).groups())
        C[u] = (x, y)
    if 'from' in desc:
        dx, dy, ref = re.search(r"([+-]?\d+),\s*([+-]?\d+)\s+from\s+(\w+)", desc).groups()
        F[u] = (ref, int(dx), int(dy))
    if 'between' in desc:
        a, b = re.search(r"between\s+(\w+)\s+and\s+(\w+)", desc).groups()
        B[a, b] = u

q = [u for u in C]
s = set()
for u in q:
    if u in s:
        continue
    s.add(u)
    for v, (t, dx, dy) in F.items():
        if t == u:
            x, y = C[u]
            C[v] = (x + dx, y + dy)
            q.append(v)
    for (a, b), t in B.items():
        if u in (a, b) and t not in s:
            if a in C and b in C:
                x1, y1 = C[a]
                x2, y2 = C[b]
                C[t] = ((x1 + x2) // 2, (y1 + y2) // 2)
                q.append(t)

print("{},{}".format(*C["SHOVEL"]))

