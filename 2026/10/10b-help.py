from queue import PriorityQueue
import math
import copy

with open("inputTest.txt") as f:
    lines = f.read().splitlines()


def findDists(map, goals):
    for goal in goals:
        q = PriorityQueue()
        q.put((0, goal))

        dists = {}
        dists[goal] = 0

        while not q.empty():
            current = q.get()
            r = current[1][0]
            c = current[1][1]
            if map[current[1]] == "#":
                continue
            nextStep = [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]
            for n in nextStep:
                if n not in dists:
                    dists[n] = current[0] + 1
                    q.put((current[0] + 1, n))
    return dists


map = {}
goals = []
for row in range(len(lines)):
    if lines[row] == "":
        print(findDists(map, goals))
        map = {}
        goals = []
    for col in range(len(lines[row])):
        symbol = lines[row][col]
        if symbol == "@":
            symbol = "."
        if symbol == "S":
            goals.append((row, col))
        map[(row, col)] = symbol
