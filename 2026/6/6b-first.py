from collections import defaultdict
from queue import PriorityQueue

with open("input.txt") as f:
    lines = f.read().splitlines()

matrix = defaultdict(set)

for line in lines:
    target, neighbours = line.split("-")
    nl = neighbours.split(",")
    matrix[target] = matrix[target].union(nl)
    for n in nl:
        matrix[n].add(target)

# corners = []
# for k, v in matrix.items():
#     if len(v) == 2:
#         corners.append(k)

fixed = ["1", "2", "3"]
corners = ["1112", "55", "689", "879"]
possible = {}
for corner in corners:
    possible[corner] = []
    allDists = {}
    for point in fixed:
        dists = {}
        dists[point] = 0

        q = PriorityQueue()
        q.put((0, point))
        found = False
        while not found:
            current = q.get()
            for n in matrix[current[1]]:
                if n == corner:
                    allDists[point] = current[0] + 1
                    found = True
                    break
                if n not in dists:
                    dists[n] = current[0] + 1
                    q.put((current[0] + 1, n))

    coord1 = (47, 30)
    coord2 = (29, 59)
    coord3 = (56, 35)
    # print(allDists)

    for i in range(
        min([coord1[0], coord2[0], coord3[0]]) - max(allDists.values()),
        max([coord1[0], coord2[0], coord3[0]]) + max(allDists.values()),
    ):
        for j in range(
            min([coord1[1], coord2[1], coord3[1]]) - max(allDists.values()),
            max([coord1[1], coord2[1], coord3[1]]) + max(allDists.values()),
        ):
            # print(i, j)
            if (
                abs(coord1[0] - i) + abs(coord1[1] - j) == allDists["1"]
                and abs(coord2[0] - i) + abs(coord2[1] - j) == allDists["2"]
                and abs(coord3[0] - i) + abs(coord3[1] - j) == allDists["3"]
            ):
                possible[corner].append((i, j))

# print(possible)

# 1112 UL, 55 DL, 689: UR, 879: DR

for ul in possible["1112"]:
    for dl in possible["55"]:
        for ur in possible["689"]:
            for dr in possible["879"]:
                if (
                    ul[0] == ur[0]
                    and ur[1] - ul[1] == 40
                    and ul[1] == dl[1]
                    and dl[0] - ul[0] == 40
                    and dl[0] == dr[0]
                    and dr[1] - dl[1] == 40
                    and dr[1] == ur[1]
                    and dr[0] - ur[0] == 40
                ):
                    print(ul, dl, ur, dr)

cornerCoordinates = {"1112": (20, 26), "55": (60, 26), "689": (20, 66), "879": (60, 66)}

targetCoord = "2026"
allDists = {}
corners.extend(fixed)
for point in corners:
    dists = {}
    dists[point] = 0

    q = PriorityQueue()
    q.put((0, point))
    found = False
    while not found:
        current = q.get()
        for n in matrix[current[1]]:
            if n == targetCoord:
                allDists[point] = current[0] + 1
                found = True
                break
            if n not in dists:
                dists[n] = current[0] + 1
                q.put((current[0] + 1, n))


coord1 = (47, 30)
coord2 = (29, 59)
coord3 = (56, 35)

print(allDists)
cornerCoordinates = {"1112": (20, 26), "55": (60, 26), "689": (20, 66), "879": (60, 66)}

for i in range(20, 61):
    for j in range(26, 67):
        # print(i, j)
        if (
            abs(coord1[0] - i) + abs(coord1[1] - j) == allDists["1"]
            and abs(coord2[0] - i) + abs(coord2[1] - j) == allDists["2"]
            and abs(coord3[0] - i) + abs(coord3[1] - j) == allDists["3"]
            and abs(cornerCoordinates["1112"][0] - i)
            + abs(cornerCoordinates["1112"][1] - j)
            == allDists["1112"]
            and abs(cornerCoordinates["55"][0] - i)
            + abs(cornerCoordinates["55"][1] - j)
            == allDists["55"]
            and abs(cornerCoordinates["689"][0] - i)
            + abs(cornerCoordinates["689"][1] - j)
            == allDists["689"]
            and abs(cornerCoordinates["879"][0] - i)
            + abs(cornerCoordinates["879"][1] - j)
            == allDists["879"]
        ):
            print(i, j)
