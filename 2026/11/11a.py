with open("input.txt") as f:
    lines = f.read().splitlines()

val = 2026
for line in lines:
    parts = line.split(" ")
    if parts[-2] == ">":
        if val <= int(parts[-1]):
            continue
    elif parts[-2] == "<":
        if val >= int(parts[-1]):
            continue
    if parts[3] == "-":
        val = int(parts[2]) - val
    else:
        val = int(parts[4]) + val
    # print(val)
print(val)
