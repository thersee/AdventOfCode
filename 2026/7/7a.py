with open("inputTest.txt") as f:
    lines = f.read().splitlines()

coordinates = {}
unfinishedLines = []
while len(lines) > 0:
    for line in lines:
        if line.__contains__("is at"):
            parts = line.split(" ")
            coords = parts[-1].split(",")
            coordinates[parts[0]] = (int(coords[0]), int(coords[1]))
        elif line.__contains__("from"):
            parts = line.split(" ")
            if parts[-1] in coordinates:
                offset = parts[2].split(",")
                coordinates[parts[0]] = (
                    coordinates[parts[-1]][0] + int(offset[0]),
                    coordinates[parts[-1]][1] + int(offset[1]),
                )
            else:
                unfinishedLines.append(line)
        elif line.__contains__("and"):
            parts = line.split(" ")
            if parts[-1] in coordinates and parts[-3] in coordinates:
                a = coordinates[parts[-1]]
                b = coordinates[parts[-3]]
                coordinates[parts[0]] = (int((a[0] + b[0]) / 2), int((a[1] + b[1]) / 2))
            else:
                unfinishedLines.append(line)
    if "SHOVEL" in coordinates:
        break
    lines = unfinishedLines
    unfinishedLines = []

print(coordinates["SHOVEL"])
