import sys

total = 0
for line in sys.stdin:
    line = line.rstrip()
    for p in range(1, len(line) + 1):
        if all(
            len(set(line[i::p]) - {'?'}) <= 1
            for i in range(p)
        ):
            total += p
            break
print(total)
