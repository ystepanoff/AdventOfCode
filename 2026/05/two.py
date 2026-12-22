import sys
sys.setrecursionlimit(1000000)

def apply(x, b):
    if b[0] == '*': return x * int(b[1:])
    if b[0] == '/': return x // int(b[1:])
    if '->' in b:  return int(str(x).replace(*b.split('->')))
    if b == 'oct': return int(f'{x:o}')
    if b == 'bksp': return x // 10
    return int(str(x) + b)

btns = [s.strip('[]') for s in input().split()]
todo, seen = {0}, set()
while todo:
    x = todo.pop()
    seen.add(x)
    todo |= {y for b in btns if (y := apply(x, b)) < 10000} - seen
print(sum(seen))

