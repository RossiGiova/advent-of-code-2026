import heapq
from collections import deque
from math import prod

with open("day10/test.txt") as file:
    blocks = file.read().strip().split("\n\n")

regions = [[list(line) for line in block.splitlines()] for block in blocks]

DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
INF = float("inf")


def find_all(region, symbol):
    return [(i, j) for i, row in enumerate(region) for j, cell in enumerate(row) if cell == symbol]


def area_of(region, start):
    seen = {start}
    queue = deque([start])
    while queue:
        i, j = queue.popleft()
        for di, dj in DIRS:
            n = (i + di, j + dj)
            if region[n[0]][n[1]] != "#" and n not in seen:
                seen.add(n)
                queue.append(n)
    return seen


def broadcast(region, positions, d):
    di, dj = DIRS[d]
    order = sorted(range(len(positions)), key=lambda k: -(positions[k][0] * di + positions[k][1] * dj))
    new = list(positions)
    occupied = set(positions)
    for k in order:
        i, j = new[k]
        target = (i + di, j + dj)
        if region[target[0]][target[1]] != "#" and target not in occupied:
            occupied.remove((i, j))
            occupied.add(target)
            new[k] = target
    return tuple(new)


def build_automaton(region, robots):
    start = tuple(robots)
    index = {start: 0}
    states = [start]
    trans = []
    k = 0
    while k < len(states):
        state = states[k]
        row = []
        for d in range(4):
            nxt = broadcast(region, state, d)
            if nxt not in index:
                index[nxt] = len(states)
                states.append(nxt)
            row.append(index[nxt])
        trans.append(row)
        k += 1
    accept = [all(region[i][j] == "S" for i, j in s) for s in states]
    return trans, accept


def minimize(trans, accept):
    block = [1 if a else 0 for a in accept]
    while True:
        keys = [(block[s],) + tuple(block[t] for t in trans[s]) for s in range(len(trans))]
        ids = {}
        new_block = [ids.setdefault(key, len(ids)) for key in keys]
        if len(ids) == len(set(block)):
            break
        block = new_block
    order = {block[0]: 0}
    queue = deque([0])
    new_trans, new_accept = [], []
    while queue:
        s = queue.popleft()
        row = []
        for t in trans[s]:
            b = block[t]
            if b not in order:
                order[b] = len(order)
                queue.append(t)
            row.append(order[b])
        new_trans.append(row)
        new_accept.append(accept[s])
    return new_trans, new_accept


def distances_to_accept(trans, accept):
    reverse = [[] for _ in trans]
    for s, row in enumerate(trans):
        for t in row:
            reverse[t].append(s)
    dist = [INF] * len(trans)
    queue = deque()
    for s, ok in enumerate(accept):
        if ok:
            dist[s] = 0
            queue.append(s)
    while queue:
        t = queue.popleft()
        for s in reverse[t]:
            if dist[s] == INF:
                dist[s] = dist[t] + 1
                queue.append(s)
    return dist


def solve(region):
    robots = find_all(region, "@")

    groups = []
    for r in robots:
        for g in groups:
            if r in g["area"]:
                g["robots"].append(r)
                break
        else:
            groups.append({"area": area_of(region, r), "robots": [r]})

    automata = []
    seen = set()
    for g in groups:
        trans, accept = minimize(*build_automaton(region, g["robots"]))
        key = (tuple(map(tuple, trans)), tuple(accept))
        if key not in seen:
            seen.add(key)
            automata.append((trans, accept))

    to_goal = [distances_to_accept(trans, accept) for trans, accept in automata]

    def heuristic(state):
        return max(dist[s] for dist, s in zip(to_goal, state))

    start = tuple(0 for _ in automata)
    if heuristic(start) == INF:
        return None
    best_g = {start: 0}
    heap = [(heuristic(start), 0, start)]
    while heap:
        f, g, state = heapq.heappop(heap)
        if g > best_g[state]:
            continue  
        if all(automata[k][1][s] for k, s in enumerate(state)):
            return g
        for d in range(4):
            nxt = tuple(automata[k][0][s][d] for k, s in enumerate(state))
            h = heuristic(nxt)
            if h == INF:
                continue  
            if g + 1 < best_g.get(nxt, INF):
                best_g[nxt] = g + 1
                heapq.heappush(heap, (g + 1 + h, g + 1, nxt))
    return None


minimums = [solve(region) for region in regions]
print(prod(minimums))