import sys

s = ''.join(sys.stdin.readlines()).rstrip().replace('\n', '')
for p in range(1, len(s) + 1):
    if all(
        len(set(s[i::p]) - {'?'}) <= 1
        for i in range(p)
    ):
        print(p)
        break
