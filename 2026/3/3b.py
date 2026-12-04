from collections import defaultdict

with open("input.txt") as f:
    lines = f.read().splitlines()

forest = dict()
for row in lines:
    for col in lines:
        forest[(row, col)] = col

squares = 0

for row in range(len(lines)):
    for col in range(len(lines[row])):
        if lines[row][col] == "#":
            for offsetR in range(0, len(lines) - row):
                if row + offsetR < len(lines):
                    for offsetC in range(1, len(lines[row]) - col):
                        if (
                            col + offsetC < len(lines[row])
                            and lines[row + offsetR][col + offsetC] == "#"
                            and row + offsetC + offsetR < len(lines)
                            and col - offsetR >= 0
                            and lines[row + offsetC][col - offsetR] == "#"
                            and lines[row + offsetC + offsetR][col + offsetC - offsetR]
                            == "#"
                        ):
                            # print("#"*10)
                            # print(row,col, offsetR, offsetC)
                            # print(row+offsetR, col+offsetC)
                            # print(row+offsetC, col-offsetR)
                            # print(row+offsetC+offsetR, col+offsetC-offsetR)
                            squares += 1

print("squares", squares)
