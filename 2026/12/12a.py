from queue import PriorityQueue
from collections import defaultdict

with open("input.txt") as f:
    lines = f.read().splitlines()

half = 9
full = 18

# half = 2
# full = 4


class Room:
    def __init__(self, name, setup, solutions):
        self.name = name
        self.setup = setup
        self.solutions = solutions

    def __repr__(self):
        return self.name


def c(point):
    if point == (0, half):
        return "u"
    if point == (half, 0):
        return "l"
    if point == (full, half):
        return "d"
    if point == (half, full):
        return "r"


def solve(m):
    # UP LEFT DOWN RIGHT
    starts = [(0, half), (half, 0), (full, half), (half, full)]
    goals = [(0, half), (half, 0), (full, half), (half, full)]
    solutions = defaultdict(dict)
    for start in starts:
        # print("#" * 10)
        # print(start)
        visited = set()

        q = PriorityQueue()
        q.put((0, start))
        while not q.empty():
            current = q.get()
            # print(current)
            visited.add(current[1])
            if current[1] in goals and current[1] != start:
                sols = solutions[c(start)]
                sols[c(current[1])] = current[0]
                sols2 = solutions[c(current[1])]
                sols2[c(start)] = current[0]
                # DOWN RIGHT LEFT UP
            for d in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                newX = current[1][0] + d[0]
                newY = current[1][1] + d[1]
                if newX < 0 or newX > full or newY < 0 or newY > full:
                    continue
                if (newX, newY) not in visited and m[(newX, newY)] != "#":
                    q.put((current[0] + 1, (newX, newY)))
    return solutions


def printMap(m):
    for row in range(full + 1):
        rowStr = ""
        for col in range(full + 1):
            rowStr += m[(row, col)]
        print(rowStr)


rooms = {}

buildMap = False
buildSetup = False
setup = []
name = ""

i = 0
m = {}
while i < len(lines):
    line = lines[i]
    if buildSetup:
        if line == "":
            buildMap = True
            buildSetup = False
            row = 0
            i += 1
        else:
            setup.append(line)
            i += 1
    elif buildMap:
        if len(line) == 0:
            i += 2
            buildMap = False
            row = 0
            solutions = solve(m)  # blir den före
            # print(name, solutions)
            rooms[name] = Room(name, setup, solutions)
        else:
            for col in range(len(lines[i])):
                # print(lines[i], col)
                m[(row, col)] = lines[i][col]
            row += 1
            i += 1

    elif line[-1] == ":":
        name = line.split(" ")[-1][1:-2]
        setup = []
        m = {}
        buildSetup = True
        i += 2
        row = 0


def toOffset(dir):
    if dir == "u":
        return (-1, 0)
    if dir == "l":
        return (0, -1)
    if dir == "d":
        return (1, 0)
    if dir == "r":
        return (0, 1)


def mirror(dir):
    if dir == "u":
        return "d"
    if dir == "l":
        return "r"
    if dir == "d":
        return "u"
    if dir == "r":
        return "l"


def solveRoom(room, rooms):
    starts = [
        ((0, half), "u"),
        ((full, half), "d"),
        ((half, full), "r"),
        ((half, 0), "l"),
    ]
    goals = {(0, half): "u", (half, 0): "l", (full, half): "d", (half, full): "r"}
    solutions = defaultdict(dict)
    for start in starts:
        # print("#" * 10)
        visited = set()
        q = PriorityQueue()
        q.put((0, start[0], start[1]))

        while not q.empty():
            current = q.get()
            # print(current)
            visited.add((current[1], current[2]))
            char = room.setup[current[1][0]][current[1][1]]
            char = rooms[char]
            # print(char)
            if current[1] in goals and current[1] != start[0]:
                if (
                    current[2] in char.solutions
                    and goals[current[1]] in char.solutions[current[2]]
                ):
                    sols = solutions[start[1]]
                    sols[c(current[1])] = (
                        current[0] + char.solutions[current[2]][goals[current[1]]]
                    )
                    sols2 = solutions[c(current[1])]
                    sols2[start[1]] = (
                        current[0] + char.solutions[current[2]][goals[current[1]]]
                    )
            else:
                toTry = []
                if current[2] in char.solutions:
                    toTry = char.solutions[current[2]]
                    # print(toTry)
                for d in toTry:
                    o = toOffset(d)
                    # print(d, o)
                    newX = current[1][0] + o[0]
                    newY = current[1][1] + o[1]
                    if newX < 0 or newX > full or newY < 0 or newY > full:
                        continue
                    if ((newX, newY), mirror(d)) not in visited:
                        cost = char.solutions[current[2]][d]
                        # print(cost, d)
                        q.put((current[0] + 1 + cost, (newX, newY), mirror(d)))
    return solutions


for i in range(9):
    newRooms = {}
    for room in rooms.values():
        solutions = solveRoom(room, rooms)
        newRooms[room.name] = Room(room.name, room.setup, solutions)
    rooms = newRooms
print(rooms["T"].solutions)
