from collections import defaultdict
from queue import PriorityQueue
import math

with open("input.txt") as f:
    lines = f.read().splitlines()

matrix = defaultdict(set)

for line in lines:
    target, neighbours = line.split("-")
    nl = neighbours.split(",")
    matrix[target] = matrix[target].union(nl)
    for n in nl:
        matrix[n].add(target)

corners = []
for k, v in matrix.items():
    if len(v) == 2:
        corners.append(k)
print(corners)
allDists = []

for corner in corners:
    dists = {}
    dists[corner] = 0

    q = PriorityQueue()
    q.put((0, corner))

    run = True
    while not q.empty():
        current = q.get()
        for n in matrix[current[1]]:
            if n not in dists:
                dists[n] = current[0] + 1
                q.put((current[0] + 1, n))
    allDists.append(dists)

for point in matrix:
    if (
        len(
            {
                allDists[0][point],
                allDists[1][point],
                allDists[2][point],
                allDists[3][point],
            }
        )
        == 1
    ):
        print(point)

print(math.sqrt(len(matrix)))
