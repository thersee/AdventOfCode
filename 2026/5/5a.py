import math

with open("input.txt") as f:
    lines = f.read().splitlines()


def append(current, toAppend: int):
    current = str(current)
    toAppend = str(toAppend)
    return int(current + toAppend)


def multiply(current, toMultiply: int):
    return current * toMultiply


def divide(current, toDivide: int):
    return math.floor(current / toDivide)


def replace(current, toReplace, toTarget: int):
    current = str(current)
    toReplace = str(toReplace)
    toTarget = str(toTarget)
    return int(str.replace(current, toReplace, toTarget))


def toOct(current: int):
    return int(oct(current)[2:])


def backspace(current: int):
    return int(current / 10)


buttons = []
outputs = set()
outputs.add(0)

for presses in range(3):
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
    outputs = outputs.union(newOutputs)
    newOutputs = set()

print(outputs)
sum = 0
for o in outputs:
    sum += o
print(sum)
