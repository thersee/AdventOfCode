from collections import defaultdict

with open('input.txt') as f:
    lines = f.read().splitlines()

forest = dict()
for row in lines:
    for col in lines:
        forest[(row,col)] = col

squares = 0

for row in range(len(lines)):
    for col in range(len(lines[row])):
        if lines[row][col] == '#':
            #print(row,col)
            for offset in range(1, len(lines[row])-col):
                if col+offset < len(lines[row]):
                    if lines[row][col+offset] == '#':
                        if row+offset < len(lines):
                            if lines[row+offset][col] == '#' and lines[row+offset][col+offset] == '#':
                                # print("#"*10)
                                # print(row,col, offset)
                                # print(row+offset, col+offset)
                                squares += 1

print("squares", squares)
