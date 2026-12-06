from collections import defaultdict
from math import isqrt

def lights_at_distance(start, distance):
    visited = {start}
    level = {start}
    for _ in range(distance):
        nextLevel = set()
        for light in level:
            for neighbor in path[light]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    nextLevel.add(neighbor)
        level = nextLevel
    return level

with open("day06/test.txt") as file:
    lines = file.read().splitlines()

path = defaultdict(set)

for line in lines:
    start, neighbors = line.split("-")
    start = int(start)
    for neighbor in neighbors.split(","):
        neighbor = int(neighbor)
        path[start].add(neighbor)
        path[neighbor].add(start)

n = isqrt(len(path))

corners = [light for light in path if len(path[light]) == 2]
firstCorner = corners[0]
firstLevel = lights_at_distance(firstCorner, n - 1)

secondCorner = next(light for light in firstLevel if len(path[light]) == 2)
secondLevel = lights_at_distance(secondCorner, n - 1)

center = firstLevel.intersection(secondLevel)
print(center)