from collections import deque
from math import prod

import numpy as np

with open("day10/test.txt") as file:
    blocks = file.read().strip().split("\n\n")

regions = [[list(line) for line in block.splitlines()] for block in blocks]

DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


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
    # stati raggiungibili da un gruppo di robot che condividono una stanza:
    # per ogni stato, dove porta ognuna delle 4 istruzioni e se è "tutti nei rifugi"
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
    # unisce gli stati che si comportano allo stesso modo per qualunque sequenza di istruzioni
    block = [1 if a else 0 for a in accept]
    while True:
        keys = [(block[s],) + tuple(block[t] for t in trans[s]) for s in range(len(trans))]
        ids = {}
        new_block = [ids.setdefault(key, len(ids)) for key in keys]
        if len(ids) == len(set(block)):
            break
        block = new_block
    # rinumera in ordine di visita dallo stato 0, così automi uguali hanno la stessa forma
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


def solve(region):
    robots = find_all(region, "@")

    # raggruppa i robot per stanza
    groups = []
    for r in robots:
        for g in groups:
            if r in g["area"]:
                g["robots"].append(r)
                break
        else:
            groups.append({"area": area_of(region, r), "robots": [r]})

    # un automa minimo per ogni stanza; quelli identici contano una volta sola
    automata = []
    seen = set()
    for g in groups:
        trans, accept = minimize(*build_automaton(region, g["robots"]))
        key = (tuple(map(tuple, trans)), tuple(accept))
        if key not in seen:
            seen.add(key)
            automata.append((trans, accept))

    # BFS sul prodotto degli automi, un livello alla volta, con numpy:
    # ogni stato combinato è codificato come un unico intero (base mista)
    sizes = [len(trans) for trans, _ in automata]
    total = prod(sizes)
    tables = [np.array(trans, dtype=np.int64) for trans, _ in automata]
    accepts = [np.array(accept, dtype=bool) for _, accept in automata]
    weights = []
    w = 1
    for size in reversed(sizes):
        weights.append(w)
        w *= size
    weights.reverse()

    visited = np.zeros(1, dtype=np.int64)  # stati già visti, ordinati
    frontier = np.zeros(1, dtype=np.int64)  # lo stato iniziale è (0, 0, ..., 0)
    steps = 0
    while frontier.size:
        digits = [(frontier // wk) % size for wk, size in zip(weights, sizes)]
        done = np.ones(frontier.size, dtype=bool)
        for acc, dg in zip(accepts, digits):
            done &= acc[dg]
        if done.any():
            return steps
        candidates = []
        for d in range(4):
            code = np.zeros(frontier.size, dtype=np.int64)
            for table, dg, wk in zip(tables, digits, weights):
                code += table[dg, d] * wk
            candidates.append(code)
        nxt = np.unique(np.concatenate(candidates))
        nxt = nxt[~np.isin(nxt, visited, assume_unique=True)]
        visited = np.union1d(visited, nxt)
        frontier = nxt
        steps += 1
    return None


minimums = [solve(region) for region in regions]
print(minimums)
print(prod(minimums))