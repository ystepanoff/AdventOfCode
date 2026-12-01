from collections import Counter as C
from math import prod
from sys import stdin

c = C(map(int, stdin.read().split()))
m = sorted(c.values())[-3:]
print(prod(t := tuple(k for k in c if c[k] in m)))
