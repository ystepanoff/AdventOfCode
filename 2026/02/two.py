from collections import Counter as C

opr = input().strip()
dst = lambda pr, t=0: [t := t + (("roygbv".index(c) - t) % 6 or 6) for c in pr][-1]
cnt = C(opr)
pr = ''.join(c * cnt[c] for c in "rvbgyo")
print(dst(pr))

