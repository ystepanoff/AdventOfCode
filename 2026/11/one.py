import sys

acc = 2026
for line in sys.stdin:
    line = line.rstrip()
    if "if" in line:
        line += " else acc"
    exec(line)
print(acc)
