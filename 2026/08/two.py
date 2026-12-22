from math import sqrt, ceil

seed = input().split()[-1]
st = int(input().split()[-1]) + 100000000000000
ln = int(input().split()[-1])

for i in range(st, st + ln):
    m, k = len(seed), i
    while k > m:
        n = ceil((sqrt(1 + 8 * (k - m)) - 1)* 0.5)
        k = m - k + n * (n + 3) // 2
    print(seed[k - 1], end="")
print()
