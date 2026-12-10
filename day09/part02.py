from z3 import Bool, Solver, PbEq, PbGe, sat, is_true

wires = {
    (True, True, False, False): "|",
    (False, False, True, True): "-",
    (False, True, False, True): "F",
    (False, True, True, False): "7",
    (True, False, False, True): "L",
    (True, False, True, False): "J",
}
dirs_of = {wire: dirs for dirs, wire in wires.items()}
moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # UP, DOWN, LEFT, RIGHT
cost_to_print = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

with open("day09/test.txt") as file:
    grid = [list(line) for line in file.read().splitlines() if line]
rows, cols = len(grid), len(grid[0])

cells = [(i, j) for i in range(rows) for j in range(cols) if grid[i][j] != "#"]
cell_set = set(cells)

edge = {}


def get_edge(a, b):
    key = (min(a, b), max(a, b))
    if key not in edge:
        edge[key] = Bool(f"e_{key[0][0]}_{key[0][1]}_{key[1][0]}_{key[1][1]}")
    return edge[key]


solver = Solver()

for (i, j) in cells:
    incident = []
    for k, (di, dj) in enumerate(moves):
        nb = (i + di, j + dj)
        e = get_edge((i, j), nb) if nb in cell_set else None
        incident.append(e)

    present = [e for e in incident if e is not None]
    solver.add(PbEq([(e, 1) for e in present], 2))

    if grid[i][j] != ".":
        dirs = dirs_of[grid[i][j]]
        for k, e in enumerate(incident):
            if e is not None:
                solver.add(e == dirs[k])


def find_loops(model):
    on = {key for key, e in edge.items() if is_true(model.eval(e, model_completion=True))}
    adj = {c: [] for c in cells}
    for a, b in on:
        adj[a].append(b)
        adj[b].append(a)
    seen, loops = set(), []
    for start in cells:
        if start in seen:
            continue
        stack, comp = [start], []
        seen.add(start)
        while stack:
            c = stack.pop()
            comp.append(c)
            for n in adj[c]:
                if n not in seen:
                    seen.add(n)
                    stack.append(n)
        loops.append(comp)
    return loops, adj


rounds = 0
while True:
    rounds += 1
    assert solver.check() == sat
    model = solver.model()
    loops, adj = find_loops(model)
    if len(loops) == 1:
        break
    for loop in loops:
        inside = set(loop)
        crossing = [e for (a, b), e in edge.items() if (a in inside) != (b in inside)]
        solver.add(PbGe([(e, 1) for e in crossing], 2))

total = 0
for (i, j) in cells:
    dirs = tuple((i + di, j + dj) in adj[(i, j)] for di, dj in moves)
    total += cost_to_print[wires[dirs]] * (1 + i + 1000 * j)
    
print(total, "giri:", rounds)