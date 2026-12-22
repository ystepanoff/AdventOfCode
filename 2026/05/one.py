def apply(x, b):
    if b[0] == '*': return x * int(b[1:])
    if b[0] == '/': return x // int(b[1:])
    if '->' in b:  return int(str(x).replace(*b.split('->')))
    if b == 'oct': return int(f'{x:o}')
    if b == 'bksp': return x // 10
    return int(str(x) + b)

buttons = [s.strip('[]') for s in input().split()]
seen = {0}
for _ in range(3):
    seen |= {apply(x, b) for x in seen for b in buttons}
print(sum(seen))
