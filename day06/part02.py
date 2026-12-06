from collections import defaultdict
from math import isqrt


def distances_from(start):
    distance = {start: 0}
    level = [start]
    while level:
        nextLevel = []
        for light in level:
            for neighbor in path[light]:
                if neighbor not in distance:
                    distance[neighbor] = distance[light] + 1
                    nextLevel.append(neighbor)
        level = nextLevel
    return distance


with open("day06/test.txt") as file:
    lines = file.read().splitlines()

posOfThreeNum = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}
target = 2026

path = defaultdict(set)
for line in lines:
    if not line:
        continue
    start, neighbors = line.split("-")
    start = int(start)
    for neighbor in neighbors.split(","):
        neighbor = int(neighbor)
        path[start].add(neighbor)
        path[neighbor].add(start)

n = isqrt(len(path))

corners = [light for light in path if len(path[light]) == 2]
firstCorner = corners[0]
dA = distances_from(firstCorner)
secondCorner = next(c for c in corners if dA[c] == n - 1)
dB = distances_from(secondCorner)

gridPos = {}
for light in path:
    r = (dA[light] + dB[light] - (n - 1)) // 2
    c = (dA[light] - dB[light] + (n - 1)) // 2
    gridPos[light] = (r, c)

for swap in [False, True]:
    for signX in [1, -1]:
        for signY in [1, -1]:
            turned = {}
            for light in gridPos:
                r, c = gridPos[light]
                if swap:
                    r, c = c, r
                turned[light] = (r * signX, c * signY)

            dx = posOfThreeNum[1][0] - turned[1][0]
            dy = posOfThreeNum[1][1] - turned[1][1]

            pos2 = (turned[2][0] + dx, turned[2][1] + dy)
            pos3 = (turned[3][0] + dx, turned[3][1] + dy)

            if pos2 == posOfThreeNum[2] and pos3 == posOfThreeNum[3]:
                x = turned[target][0] + dx
                y = turned[target][1] + dy
                print(f"{x},{y}")