import math
from functools import cache

with open("input.txt") as f:
    lines = f.read()

lines = str.replace(lines, "\n", "")


def isEqual(first, second):
    if first == second:
        # print("hej")
        return True, first
    newFirst = ""
    if "?" in first or "?" in second:
        for i in range(len(first)):
            f = first[i]
            s = second[i]
            # print(f, s)
            if f == s:  # noqa: SIM114
                newFirst += s
            elif f == "?":
                newFirst += s
            else:
                if s != "?":
                    return False, newFirst
                else:
                    newFirst += f
    else:
        return False, first
    return True, newFirst


def matches(part, line):
    # print(part, line)
    for i in range(0, len(line), len(part)):
        # print(part, line[i : i + len(part)])
        if i + len(part) <= len(line):
            # print("här", isEqual(part, line[i : i + len(part)]))
            e, part = isEqual(part, line[i : i + len(part)])
            if not e:
                return False, part
    if i == len(line):
        # print(2)
        return True, part
        # need to validate last iteration
    rest = line[i:]
    if len(rest) > 0:
        # print(part[: len(rest)], rest)
        e, _ = isEqual(part[: len(rest)], rest)
        if e:
            # print("3")
            return True, part


for i in range(1, len(lines)):
    candidate = lines[:i]
    m, c = matches(candidate, lines)
    if m:
        print(len(c))
        break
