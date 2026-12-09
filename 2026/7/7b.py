import math
import sympy as sp

with open("input.txt") as f:
    lines = f.read().splitlines()

unknowns = set()

for line in lines:
    if line.__contains__("is at"):
        parts = line.split(" ")
        coords = parts[-1].split(",")
        intCoords = (int(coords[0]), int(coords[1]))
        unknowns.add(parts[0])

    elif line.__contains__("from"):
        parts = line.split(" ")
        offset = parts[2].split(",")
        unknowns.add(parts[0])
        unknowns.add(parts[-1])

    elif line.__contains__("between"):
        parts = line.split(" ")
        unknowns.add(parts[0])
        unknowns.add(parts[-1])
        unknowns.add(parts[-3])

unknowns = list(unknowns)
matrix = []

for line in lines:
    row = [0] * (len(unknowns) + 1)
    if line.__contains__("is at"):
        parts = line.split(" ")
        coords = parts[-1].split(",")
        index = unknowns.index(parts[0])
        row[index] = 1
        row[-1] = int(coords[1])

    elif line.__contains__("from"):
        parts = line.split(" ")
        offset = parts[2].split(",")
        index = unknowns.index(parts[0])
        row[index] = 1
        index = unknowns.index(parts[-1])
        row[index] = -1
        row[-1] = int(offset[1])

    elif line.__contains__("between"):
        parts = line.split(" ")

        index = unknowns.index(parts[0])
        row[index] = 2
        index = unknowns.index(parts[-1])
        row[index] = -1
        index = unknowns.index(parts[-3])
        row[index] = -1
        row[-1] = 0

    matrix.append(row)

augmented_m = sp.Matrix(matrix)

solution = augmented_m.rref()
sol_m = solution[0]
pivot = solution[1]
shovel = unknowns.index("X")
print(shovel, pivot, sol_m.row(pivot.index(shovel)))
