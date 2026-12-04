import math

with open("input.txt") as f:
    lines = f.read().splitlines()


def isEqual(first, second):
    if first == second:
        # print("hej")
        return True
    if "?" in first or "?" in second:
        for i in range(len(first)):
            f = first[i]
            s = second[i]
            # print(f, s)
            if f != s and not (f == "?" or s == "?"):
                return False
        return True
    return False


def matches(part, line):
    for i in range(0, len(line), len(part)):
        # print(part, line[i : i + len(part)])
        if i + len(part) <= len(line):
            # print("här")
            if not isEqual(part, line[i : i + len(part)]):
                return False
    if i == len(line):
        print(2)
        return True
        # need to validate last iteration
    rest = line[i:]
    if len(rest) > 0:
        # print(len(rest), i)
        if isEqual(part[: len(rest)], rest):
            # print("3")
            return True


def isSolution(part, line):
    # if index >= len(line) or line[index == "?"]:
    #     return -1
    # else:
    m = matches(part, line)
    if m:
        # print(part)
        return len(part)
    else:
        return -1
    # else:
    #     return isSolution(index + 1, line)


def solve(line):
    possible = []
    oldPossible = []
    for i in range(len(line)):
        # print("#" * 10)
        if line[i] == "?":
            for c in "roygbv":
                for l in oldPossible:
                    newLine = l[:i] + c
                    possible.append(newLine)
                if oldPossible == []:
                    possible.append(c)
        else:
            # print(possible, oldPossible)
            for l in oldPossible:
                possible.append(l[:i] + line[i])
            if oldPossible == []:
                possible.append(line[0])
        # print(possible)
        for p in possible:
            # print("possible", p)
            s = isSolution(p, line)
            if s != -1:
                # print(p, s)
                return s
        oldPossible.extend(possible)
        possible = []


sum = 0
for line in lines:
    sum += solve(line)
print(sum)
# print(matches("or", "o??v???y"))
# print(isEqual("or", "?v"))
