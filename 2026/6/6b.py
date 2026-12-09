from collections import defaultdict
from queue import PriorityQueue

with open("input.txt") as f:
    lines = f.read().splitlines()

matrix = defaultdict(set)

for line in lines:
    target, neighbours = line.split("-")
    nl = neighbours.split(",")
    matrix[target] = matrix[target].union(nl)
    for n in nl:
        matrix[n].add(target)

allDists = {}

for point in matrix:
    # print(point)
    dists = {}
    dists[point] = 0

    q = PriorityQueue()
    q.put((0, point))

    while not q.empty():
        current = q.get()
        for n in matrix[current[1]]:
            if n not in dists:
                dists[n] = current[0] + 1
                q.put((current[0] + 1, n))
    allDists[point] = dists

fixed = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

for node in matrix:
    if node in fixed:
        continue

    possible = []
    for i in range(20, 67):
        for j in range(20, 67):
            mightBePossible = True
            for f, c in fixed.items():
                if abs(c[0] - i) + abs(c[1] - j) != allDists[f][node]:
                    mightBePossible = False
                    break
            if mightBePossible:
                possible.append((i, j))

    if len(possible) == 1:
        if node == "2026":
            print("answer:", possible[0])
            break
        else:
            fixed[node] = possible[0]
