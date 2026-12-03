with open("day03/test.txt") as file:
    grid = [list(line) for line in file.read().splitlines()]

rows = len(grid)
cols = len(grid[0])
trees = [(i, j) for i in range(rows) for j in range(cols) if grid[i][j] == "#"]


def is_tree(i, j):
    return 0 <= i < rows and 0 <= j < cols and grid[i][j] == "#"


result = 0
for (i, j) in trees:
    for (k, l) in trees:
        a = k - i
        b = l - j
        if a < 0 or b <= 0:
            continue
        if is_tree(i + b, j - a) and is_tree(k + b, l - a):
            result += 1

print(result)