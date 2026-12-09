import math

with open("input.txt") as f:
    lines = f.read().splitlines()


def append(current, toAppend: int):
    current = str(current)
    if len(current) == 4:
        return int(current)
    toAppend = str(toAppend)
    return int(current + toAppend)


def multiply(current, toMultiply: int):
    prod = current * toMultiply
    prod = str(prod)
    if len(prod) > 4:
        return current
    return current * toMultiply


def divide(current, toDivide: int):
    return math.floor(current / toDivide)


def replace(current, toReplace, toTarget: int):
    current = str(current)
    toReplace = str(toReplace)
    toTarget = str(toTarget)
    return int(str.replace(current, toReplace, toTarget))


def toOct(current: int):
    o = oct(current)[2:]
    if len(o) > 4:
        return current
    return int(o)


def backspace(current: int):
    return int(current / 10)


buttons = []
outputs = set()
outputs.add(0)

while True:
    newOutputs = set()
    for current in outputs:
        for button in lines[0].split(" "):
            button = button[1:-1]
            if button == "oct":
                newOutputs.add(toOct(current))
            elif button == "bksp":
                newOutputs.add(backspace(current))
            elif button[0] == "*":
                newOutputs.add(multiply(current, int(button[1])))
            elif button[0] == "/":
                newOutputs.add(divide(current, int(button[1])))
            elif len(button) == 4 and button[1] == "-":
                newOutputs.add(replace(current, int(button[0]), int(button[3])))
            else:
                newOutputs.add(append(current, int(button)))
    outputs2 = outputs.union(newOutputs)
    if len(outputs2) == len(outputs):
        break
    newOutputs = set()
    outputs = outputs2

sum = 0
for o in outputs:
    sum += o
print(sum)
