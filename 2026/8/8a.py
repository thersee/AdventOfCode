seed = "abcde"
pStart = 60
pLength = 8

passwordString = seed
round = 1
while len(passwordString) < pStart + pLength:
    newPart = passwordString[round - 1 : round - 1 + round]
    # print(newPart)
    for i in range(len(newPart) - 1, -1, -1):
        passwordString += newPart[i]
    # print(passwordString)
    round += 1

print(passwordString[pStart - 1 : pStart - 1 + pLength])
