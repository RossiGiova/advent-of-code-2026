def print_grid(grid):
    for row in grid:
        line = ""
        for el in row:
            line += el
        print(line) 

def neighbor_status(i, j):
    status = []
    for k, (di, dj) in enumerate(moves):
        ni, nj = i + di, j + dj
        if not (0 <= ni < rows and 0 <= nj < cols):
            status.append(False)          
        elif grid[ni][nj] == "#":
            status.append(False)         
        elif grid[ni][nj] == ".":
            status.append(None)        
        else:
            status.append(dirs_of[grid[ni][nj]][opposite[k]])
    return tuple(status)

with open("day09/test.txt") as file:
    grid = [list(line) for line in file.read().splitlines()]


# [UP, DOWN, LEFT, RIGHT] come spostamento (riga, colonna)
moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
# la direzione opposta: UP<->DOWN, LEFT<->RIGHT
opposite = [1, 0, 3, 2]

rows = len(grid)
cols = len(grid[0])

cost_to_print = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}
#[UP, DOWN, LEFT, RIGHT]: wire
wires = {
    (True, True, False, False): "|",
    (False, False, True, True): "-",
    (False, True, False, True): "F",
    (False, True, True, False): "7",
    (True, False, False, True): "L",
    (True, False, True, False): "J"
}

dirs_of = {wire: dirs for dirs, wire in wires.items()}


print_grid(grid)

result = 0

changed = True
while changed:
    changed = False
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == ".":
                status = neighbor_status(i, j)
                candidates = []
                for dirs, wire in wires.items():
                    if all(s is None or s == d for s, d in zip(status, dirs)):
                        candidates.append(wire)
                if len(candidates) == 1:
                    grid[i][j] = candidates[0]
                    changed = True

result = 0
for i in range(rows):
    for j in range(cols):
        if grid[i][j] in cost_to_print:
            result += cost_to_print[grid[i][j]] * (1 + i + 1000 * j)

print(result)