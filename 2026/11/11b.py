import math

with open("input.txt") as f:
    lines = f.read().splitlines()


class Interval:
    def __init__(self, start, stop):
        self.start = start
        self.stop = stop

    def __repr__(self):
        return "[" + str(self.start) + "," + str(self.stop) + "]"

    def __lt__(self, other):
        return self.start < other.start

    def addDelta(self, delta):
        self.start = self.start + delta
        self.stop = self.stop + delta

    def shift(self, delta):
        oldStart = self.start
        self.start = delta - self.stop
        self.stop = delta - oldStart

    def countVals(self):
        return self.stop - self.start + 1


targets = [Interval(2026, 2026)]
valid = [[min, max]]

for i in range(len(lines) - 1, -1, -1):
    print(len(targets))
    newTargets = []
    line = lines[i]
    # print(targets)
    parts = line.split(" ")
    if len(parts) == 5:
        if parts[3] == "+":
            for target in targets:
                target.addDelta(-1 * int(parts[4]))
                newTargets.append(target)
        elif parts[3] == "-":
            for target in targets:
                target.shift(int(parts[2]))
                newTargets.append(target)
    else:
        if parts[-2] == "<":
            boundary = int(parts[-1])
            for target in targets:
                if boundary <= target.stop:
                    start = max(target.start, boundary)
                    newTargets.append(Interval(start, target.stop))

            if parts[3] == "+":
                for target in targets:
                    target.addDelta(-1 * int(parts[4]))
                    if target.start < boundary:
                        stop = min(target.stop, boundary - 1)
                        newTargets.append(Interval(target.start, stop))
            elif parts[3] == "-":
                for target in targets:
                    target.shift(int(parts[2]))
                    if target.start < boundary:
                        stop = min(target.stop, boundary - 1)
                        newTargets.append(Interval(target.start, stop))

        elif parts[-2] == ">":
            boundary = int(parts[-1])
            for target in targets:
                if target.start <= boundary:
                    stop = min(target.stop, boundary)
                    newTargets.append(Interval(target.start, stop))

            if parts[3] == "+":
                for target in targets:
                    target.addDelta(-1 * int(parts[4]))
                    if target.stop > boundary:
                        start = max(target.start, boundary + 1)
                        newTargets.append(Interval(start, target.stop))
            elif parts[3] == "-":
                for target in targets:
                    target.shift(int(parts[2]))
                    if target.stop > boundary:
                        start = max(target.start, boundary + 1)
                        newTargets.append(Interval(start, target.stop))

    newTargets = sorted(newTargets)
    # print("#" * 10)
    # print(newTargets)
    targets = []
    if len(newTargets) > 1:
        i = 0
        while i < len(newTargets):
            t1 = newTargets[i]
            if i + 1 == len(newTargets):
                targets.append(t1)
                break
            t2 = newTargets[i + 1]
            if t1.stop >= t2.start or t1.stop + 1 == t2.start:
                targets.append(Interval(t1.start, max(t1.stop, t2.stop)))
                i += 2
            else:
                targets.append(t1)
                i += 1
    else:
        targets = newTargets
    # print(targets)

answer = 0
for t in targets:
    answer += t.countVals()
print(answer)
