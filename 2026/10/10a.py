from queue import PriorityQueue
import math

with open("input.txt") as f:
    lines = f.read().splitlines()


def solve(map, robots):
    solutions = []
    for robot in robots:
        q = PriorityQueue()
        q.put((0, robot))

        dists = {}
        dists[robot] = 0

        while not q.empty():
            current = q.get()
            r = current[1][0]
            c = current[1][1]
            if map[current[1]] == "S":
                solutions.append(current[0])
                break
            if map[current[1]] == "#":
                continue
            nextStep = [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]
            for n in nextStep:
                if n not in dists:
                    dists[n] = current[0] + 1
                    q.put((current[0] + 1, n))
    return solutions


map = {}
robots = []
tot = 1
for row in range(len(lines)):
    if lines[row] == "":
        tot *= sum(solve(map, robots))
        map = {}
        robots = []
    for col in range(len(lines[row])):
        symbol = lines[row][col]
        if symbol == "@":
            robots.append((row, col))
            symbol = "."
        map[(row, col)] = symbol

print(tot)
