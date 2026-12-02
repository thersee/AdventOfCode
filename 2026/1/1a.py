from collections import defaultdict
import functools

def comp(l1, l2):
    return l2[1] - l1[1]

with open('input.txt') as f:
    lines = f.read().splitlines()
tot = defaultdict()

for line in lines:
    n = tot.get(line,0)
    n += 1
    tot[line] = n

l = list()
for (k,v) in tot.items():
    l.append((k,v))


l = sorted(l, key=functools.cmp_to_key(comp))

print(int(l[0][0])*int(l[1][0])*int(l[2][0]))