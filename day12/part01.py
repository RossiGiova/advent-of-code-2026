import heapq
import re
from collections import deque

INF = float("inf")
L, R, U, D = 0, 1, 2, 3 

NEXT = {L: (0, -1, R), R: (0, 1, L), U: (-1, 0, D), D: (1, 0, U)}


def read_rooms(path):
    with open(path) as file:
        text = file.read()
    rooms = {}
    for name, body in re.findall(r'Room "(.)":\s*\n(.*?)(?=\nRoom "|\Z)', text, re.S):
        grids = [block.split() for block in body.strip().split("\n\n") if block.strip()]
        rooms[name] = {"recursive": grids[0], "mundane": grids[1]}
    return rooms


def door_cells(n):
    m = n // 2
    return [(m, 0), (m, n - 1), (0, m), (n - 1, m)]  # L, R, U, D


def room_costs(grid):

    n = len(grid)
    doors = door_cells(n)
    costs = []
    for start in doors:
        dist = {start: 0}
        queue = deque([start])
        while queue:
            i, j = queue.popleft()
            for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                a, b = i + di, j + dj
                if 0 <= a < n and 0 <= b < n and grid[a][b] == "." and (a, b) not in dist:
                    dist[(a, b)] = dist[(i, j)] + 1
                    queue.append((a, b))
        costs.append([dist.get(door, INF) for door in doors])
    return costs


def dijkstra(names, costs, sources):
    n = len(names)
    dist = {s: 0 for s in sources}
    heap = [(0, s) for s in sources]
    while heap:
        d, (i, j, p) = heapq.heappop(heap)
        if d > dist[(i, j, p)]:
            continue
        moves = [((i, j, q), costs[names[i][j]][p][q]) for q in range(4) if q != p]
        di, dj, entry = NEXT[p]
        if 0 <= i + di < n and 0 <= j + dj < n:
            moves.append(((i + di, j + dj, entry), 1))
        for node, w in moves:
            if d + w < dist.get(node, INF):
                dist[node] = d + w
                heapq.heappush(heap, (d + w, node))
    return dist


def solve(rooms, expansions):
    n = len(rooms["T"]["recursive"])
    m = n // 2
    outer = [(m, 0, L), (m, n - 1, R), (0, m, U), (n - 1, m, D)]

    costs = {x: room_costs(rooms[x]["mundane"]) for x in rooms}
    for _ in range(expansions):
        new_costs = {}
        for x in rooms:
            names = rooms[x]["recursive"]
            new_costs[x] = []
            for start in outer:
                dist = dijkstra(names, costs, [start])
                new_costs[x].append([dist.get(door, INF) for door in outer])
        costs = new_costs

    names = rooms["T"]["recursive"]
    dist = dijkstra(names, costs, [(i, 0, L) for i in range(n)])
    return min(dist.get((i, n - 1, R), INF) for i in range(n))


rooms = read_rooms("day12/test.txt")
print(solve(rooms, 8))