import copy
import sys

sys.setrecursionlimit(20000000)

with open("input.txt") as f:
    lines = f.read().splitlines()

known = {}
targetLength = 0
for row in range(len(lines)):
    for col in range(len(lines[0])):
        if lines[row][col] != "#":
            targetLength += 1
        known[(row, col)] = lines[row][col]

for row in range(-1, len(lines)):
    known[(row, -1)] = "#"
    known[(row, len(lines[0]))] = "#"
for col in range(-1, len(lines[0])):
    known[(-1, col)] = "#"
    known[(len(lines), col)] = "#"

openDown = ["|", "7", "F"]
openUp = ["|", "J", "L"]
openRight = ["-", "L", "F"]
openLeft = ["-", "J", "7"]

blockedUp = ["#", "7", "F", "-"]
blockedDown = ["#", "L", "J", "-"]
blockedLeft = ["#", "L", "F", "|"]
blockedRight = ["#", "J", "7", "|"]


def findPart(row, col, newKnown):
    connAbove = newKnown[(row - 1, col)] in openDown
    connUnder = newKnown[(row + 1, col)] in openUp
    connLeft = newKnown[(row, col - 1)] in openRight
    connRight = newKnown[(row, col + 1)] in openLeft
    if connAbove and connUnder:
        return "|"
    if connAbove and connRight:
        return "L"
    if connAbove and connLeft:
        return "J"
    if connLeft and connRight:
        return "-"
    if connLeft and connUnder:
        return "7"
    if connRight and connUnder:
        return "F"

    blockAbove = newKnown[(row - 1, col)] in blockedDown
    blockUnder = newKnown[(row + 1, col)] in blockedUp
    blockLeft = newKnown[(row, col - 1)] in blockedRight
    blockRight = newKnown[(row, col + 1)] in blockedLeft

    if [blockLeft, blockRight, blockUnder, blockAbove].count(True) > 2:
        return "."
    if blockAbove and blockUnder:
        return "-"
    if blockAbove and blockRight:
        return "7"
    if blockAbove and blockLeft:
        return "F"
    if blockRight and blockLeft:
        return "|"
    if blockRight and blockUnder:
        return "J"
    if blockLeft and blockUnder:
        return "L"

    if connAbove:
        if blockLeft and blockRight:
            return "|"
        if blockLeft and blockUnder:
            return "L"
        if blockRight and blockUnder:
            return "J"
    if connLeft:
        if blockAbove and blockUnder:
            return "-"
        if blockAbove and blockRight:
            return "7"
        if blockUnder and blockRight:
            return "J"
    if connRight:
        if blockUnder and blockAbove:
            return "-"
        if blockUnder and blockLeft:
            return "L"
        if blockAbove and blockLeft:
            return "F"
    if connUnder:
        if blockLeft and blockAbove:
            return "F"
        if blockLeft and blockRight:
            return "|"
        if blockAbove and blockRight:
            return "7"
    return "."


def solve(known1):
    new = 1
    while new > 0:
        new = 0
        for row in range(len(lines)):
            for col in range(len(lines[0])):
                if known1[(row, col)] == ".":
                    val = findPart(row, col, known1)
                    if val != ".":
                        new += 1
                        known1[(row, col)] = val
    return known1


known = solve(known)
# print(known)


def printMap(iknown):
    print("#" * 10)
    for row in range(len(lines)):
        r = ""
        for col in range(len(lines[0])):
            r += iknown[(row, col)]
        print(r)
    print("#" * 10)


def findPossible(row, col, newKnown):
    suggestion = findPart(row, col, newKnown)
    if suggestion != ".":
        return [suggestion]
    possible = []
    connAbove = newKnown[(row - 1, col)] in openDown
    connUnder = newKnown[(row + 1, col)] in openUp
    connLeft = newKnown[(row, col - 1)] in openRight
    connRight = newKnown[(row, col + 1)] in openLeft

    blockAbove = newKnown[(row - 1, col)] in blockedDown
    blockUnder = newKnown[(row + 1, col)] in blockedUp
    blockLeft = newKnown[(row, col - 1)] in blockedRight
    blockRight = newKnown[(row, col + 1)] in blockedLeft

    if connAbove:
        if not blockRight:
            possible.append("L")
        if not blockUnder:
            possible.append("|")
        if not blockLeft:
            possible.append("J")
    elif connUnder:
        if not blockRight:
            possible.append("F")
        if not blockAbove:
            possible.append("|")
        if not blockLeft:
            possible.append("7")
    elif connLeft:
        if not blockRight:
            possible.append("-")
        if not blockUnder:
            possible.append("7")
        if not blockAbove:
            possible.append("J")
    elif connRight:
        if not blockLeft:
            possible.append("-")
        if not blockUnder:
            possible.append("F")
        if not blockAbove:
            possible.append("L")
    elif [blockAbove, blockUnder, blockRight, blockLeft].count(True) <= 2:
        possible.extend(["F", "7", "L", "J", "-", "|"])
    return possible


def findDir(symbol, lastdir):
    # print(symbol, lastdir)
    if symbol == "F":
        if lastdir == "u":
            return "r"
        else:
            return "d"
    if symbol == "7":
        if lastdir == "u":
            return "l"
        else:
            return "d"
    if symbol == "L":
        if lastdir == "d":
            return "r"
        else:
            return "u"
    if symbol == "J":
        if lastdir == "d":
            return "l"
        else:
            return "u"
    if symbol == "-":
        return lastdir
    if symbol == "|":
        return lastdir


def getNextCoord(row, col, dir):
    # print(dir)
    if dir == "r":
        return (row, col + 1)
    if dir == "l":
        return (row, col - 1)
    if dir == "u":
        return (row - 1, col)
    if dir == "d":
        return (row + 1, col)


startR = 0  # 1
startC = 0  # 1
startDir = "d"  # "u"
newKnown = copy.deepcopy(known)
lengthTraversed = 0


def findNext(newKnown, currRow, currCol, dir, lengthTraversed):
    if currRow == startR and currCol == startC and lengthTraversed != 0:
        # print("loooop", lengthTraversed)
        return lengthTraversed == targetLength, newKnown
    next = []
    if newKnown[(currRow, currCol)] != ".":
        next = [newKnown[(currRow, currCol)]]
    else:
        next = findPossible(currRow, currCol, newKnown)
        # print("next", next)
    for n in next:
        if newKnown[(currRow, currCol)] == ".":
            # print(n, "yes")
            newNewKnown = copy.deepcopy(newKnown)
            newNewKnown[(currRow, currCol)] = n
            newNewKnown = solve(newNewKnown)
            # print(newNewKnown)
        else:
            newNewKnown = newKnown
        nextDir = findDir(n, dir)
        (nextRow, nextCol) = getNextCoord(currRow, currCol, nextDir)
        # print("next", n, nextDir, nextRow, nextCol)
        # printMap(newNewKnown)
        possible, newKnown1 = findNext(
            newNewKnown, nextRow, nextCol, nextDir, lengthTraversed + 1
        )
        if possible:
            return possible, newKnown1
    # print("wrong")
    return False, {}


res = findNext(newKnown, startR, startC, startDir, 0)
# printMap(res[1])

cost = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
printTime = 0
for row in range(len(lines)):
    for col in range(len(lines[0])):
        if res[1][(row, col)] in [".", "#"]:
            continue
        printTime += (1 + row + col * 1000) * cost[res[1][(row, col)]]

print(printTime)
