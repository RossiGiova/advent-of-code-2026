from collections import deque
from functools import lru_cache
from math import prod

with open("day10/test.txt") as file:
    blocks = file.read().strip().split("\n\n")

regions = [[list(line) for line in block.splitlines()] for block in blocks]


def find_all(region, symbol):
    return [(i, j) for i, row in enumerate(region) for j, cell in enumerate(row) if cell == symbol]


def bfs(region, start):
    distance = {start: 0}
    queue = deque([start])
    while queue:
        i, j = queue.popleft()
        for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            ni, nj = i + di, j + dj
            if region[ni][nj] != "#" and (ni, nj) not in distance:
                distance[(ni, nj)] = distance[(i, j)] + 1
                queue.append((ni, nj))
    return distance


for region in regions:
    robots = find_all(region, "@")
    shelters = find_all(region, "S")

    # dist[r][s] = mosse del robot r per arrivare al rifugio s (None se irraggiungibile)
    dist = []
    for robot in robots:
        distance = bfs(region, robot)
        dist.append([distance.get(shelter) for shelter in shelters])

    for row in dist:
        print(row)
    print()

def min_assignment(dist):
    n_shelters = len(dist[0])

    @lru_cache(maxsize=None)
    def best(r, used):
        # r = primo robot ancora senza rifugio, used = rifugi già occupati (bitmask)
        if r == len(dist):
            return 0
        result = None
        for s in range(n_shelters):
            if dist[r][s] is not None and not used & (1 << s):
                rest = best(r + 1, used | (1 << s))
                if rest is not None and (result is None or dist[r][s] + rest < result):
                    result = dist[r][s] + rest
        return result

    return best(0, 0)


minimums = []
for region in regions:
    robots = find_all(region, "@")
    shelters = find_all(region, "S")

    # dist[r][s] = mosse del robot r per arrivare al rifugio s (None se irraggiungibile)
    dist = []
    for robot in robots:
        distance = bfs(region, robot)
        dist.append([distance.get(shelter) for shelter in shelters])

    minimums.append(min_assignment(dist))

print(minimums)
print(prod(minimums))