import sys

g = sys.stdin.readlines()
t = {
    i + 1j * j
    for i, r in enumerate(g)
    for j, c in enumerate(r.strip())
    if c == '#'
}

print(sum(
    {p + a, p + 1j * a, p + a * (1 + 1j)} <= t
    for p in t
    for a in range(1, len(g))
))
