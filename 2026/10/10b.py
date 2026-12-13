from queue import PriorityQueue
import math

with open("input.txt") as f:
    lines = f.read().splitlines()


def findDists(map, goals):
    dists = {}
    for goal in goals:
        q = PriorityQueue()
        q.put((0, goal))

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


def getMaxDist(robots, dists):
    d = []
    for r in robots:
        d.append(dists[r])
    return max(d)


def solve(map, robots, dists):
    q = PriorityQueue()
    h = getMaxDist(robots, dists)
    q.put((0 + h, 0, robots))
    visited = set()

    while not q.empty():
        current = q.get()

        robots = current[2]
        solved = True
        for robot in robots:
            if map[robot] != "S":
                solved = False
                break
        if solved:
            return current[1]

        nextStep = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for n in nextStep:
            nextRobots = []
            for r in robots:
                nr = (r[0] + n[0], r[1] + n[1])
                if map[nr] == "#":
                    nextRobots.append(r)
                else:
                    nextRobots.append(nr)
            if str(nextRobots) in visited:
                continue
            visited.add(str(nextRobots))
            q.put(
                (
                    current[1] + 1 + getMaxDist(nextRobots, dists),
                    current[1] + 1,
                    nextRobots,
                )
            )


map = {}
robots = []
goals = []
tot = 1
for row in range(len(lines)):
    if lines[row] == "":
        dists = findDists(map, goals)
        # print(dists)
        s = solve(map, robots, dists)
        print(s)
        tot *= s
        map = {}
        robots = []
        goals = []
    for col in range(len(lines[row])):
        symbol = lines[row][col]
        if symbol == "@":
            robots.append((row, col))
            symbol = "."
        if symbol == "S":
            goals.append((row, col))
        map[(row, col)] = symbol

print(tot)
