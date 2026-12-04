import collections
import pathlib

raw = pathlib.Path('input.txt').read_text()
parsed = raw.split("\n")
ids = [int(i) for i in parsed if i]
counts = collections.defaultdict(lambda: 0)
for i in ids:
    counts[i] += 1

ordered = sorted(set(ids), key=lambda x:counts[x], reverse=True)
top_3 = ordered[:3]
print(top_3)
bottom_3 = ordered[-3:]
print(bottom_3)
