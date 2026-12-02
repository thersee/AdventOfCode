with open('input.txt') as f:
    program = f.read().splitlines()[0]

#program = 'obbvb'
waypoints = "roygbv"

cur = 'r'
botPos = 0
curPos = str.find(waypoints, cur)
for ins in program:
    nextPos = str.find(waypoints, ins)
    print(curPos, ins, nextPos)
    if nextPos > curPos:
        botPos += (nextPos-curPos)
    elif nextPos == curPos:
        botPos += 6
    else:
        botPos += (6+nextPos-curPos)
    curPos = nextPos
    print(botPos)

print(botPos)
    
