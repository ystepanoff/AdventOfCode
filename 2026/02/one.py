pr, s, t = input().strip(), "roygbv", 0
print([t := t + ((s.index(c) - t) % 6 or 6) for c in pr][-1])
