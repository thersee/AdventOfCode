with open("input.txt") as f:
    lines = f.read().splitlines()

known = {}
for row in range(len(lines)):
    for col in range(len(lines[0])):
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


def findPart(row, col):
    connAbove = known[(row - 1, col)] in openDown
    connUnder = known[(row + 1, col)] in openUp
    connLeft = known[(row, col - 1)] in openRight
    connRight = known[(row, col + 1)] in openLeft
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

    blockAbove = known[(row - 1, col)] in blockedDown
    blockUnder = known[(row + 1, col)] in blockedUp
    blockLeft = known[(row, col - 1)] in blockedRight
    blockRight = known[(row, col + 1)] in blockedLeft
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


new = 1
while new > 0:
    new = 0
    for row in range(len(lines)):
        for col in range(len(lines[0])):
            if known[(row, col)] == ".":
                val = findPart(row, col)
                if val != ".":
                    new += 1
                    known[(row, col)] = val

cost = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
printTime = 0
for row in range(len(lines)):
    for col in range(len(lines[0])):
        if known[(row, col)] in [".", "#"]:
            continue
        printTime += (1 + row + col * 1000) * cost[known[(row, col)]]

print(printTime)
