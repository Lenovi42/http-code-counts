import sys

counts = {}

for line in sys.stdin:
    if not line.strip():
        continue
    code = int(line)
    if code in counts:
        counts[code] += 1
    else:
        counts[code] = 1

for code in sorted(counts):
    print(code, counts[code])
