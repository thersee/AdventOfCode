from collections import defaultdict

with open('input.txt') as f:
    program = f.read().splitlines()[0]

total = defaultdict(int)
#program = 'roygbvroygbvroygbv'
waypoints = "rvbgyo"


for ins in program:
    tot = total.get(ins, 0) +1
    total[ins] = tot

s = 0
last = 'r'
cost = 6
for w in waypoints:
    while w != last:
        cost -= 1
        break
    if w in total.keys():
        s += cost
        n = total[w]-1
        s += n*6
        last = w
        cost = 6
print(s)


    
