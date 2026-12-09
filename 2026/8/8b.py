seed = "abcde"  # vnjqwtdb
pStart = 60  # 1683
pLength = 8  # 16


def findLowestNeededRounds(index):
    found = False
    neededRounds = 1
    while not found:
        if len(seed) + neededRounds * (neededRounds + 1) / 2 >= index:
            found = True
        else:
            neededRounds += 1

    return neededRounds


password = ""
for index in range(100000000000000 + pStart, 100000000000000 + pStart + pLength):
    while index > len(seed):
        lowest = findLowestNeededRounds(index)
        nextIndex = lowest
        length = int(len(seed) + lowest * (lowest + 1) / 2)

        diff = length - index
        nextIndex += diff
        index = nextIndex
    password += seed[nextIndex - 1]

print(password)
