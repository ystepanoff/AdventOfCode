seed = input().split()[-1]
st = int(input().split()[-1]) - 1
ln = int(input().split()[-1])

p, n = seed, 0
while len(p) < ln + st:
    p += p[n:n+n+1][::-1]
    n += 1
print(p[st:st+ln])
