import sys

t = {
    i + 1j * j
    for i, r in enumerate(sys.stdin)
    for j, c in enumerate(r.strip())
    if c == '#'
}

print(sum(
    p + 1j * (q - p) in t
    and q + 1j * (q - p) in t 
    for p in t
    for q in t
    if p != q
) >> 2)
