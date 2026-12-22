from sympy import Matrix
import numpy as np
import sys

lines = [s.replace(",", " ").split() for s in sys.stdin if s.strip()]
points = sorted({p for line in lines for p in line if p.isupper()})
idx = {p: i for i, p in enumerate(points)}

A = np.zeros((len(lines), len(points)), dtype=int)
b = np.zeros((len(lines), 2), dtype=int)

for i, line in enumerate(lines):
    match line:
        case [u, "is", "at", x, y]:
            x, y = int(x), int(y)
            A[i, idx[u]] = 1
            b[i] = [x, y]
        case [u, "is", dx, dy, "from", v]:
            dx, dy = int(dx), int(dy)
            A[i, idx[u]] += 1
            A[i, idx[v]] -= 1
            b[i] = [dx, dy]
        case [u, "is", "between", v, "and", t]:
            A[i, idx[u]] += 2
            A[i, idx[v]] -= 1
            A[i, idx[t]] -= 1

M, p = Matrix(A).row_join(Matrix(b)).rref()
print(*M[p.index(idx["SHOVEL"]), -2:], sep=",")
