with open("day03/test.txt") as file:
    grid = [list(line) for line in file.read().splitlines()]

result = 0
rows = len(grid)
cols = len(grid[0])
for i in range(rows):
    for j in range(cols):
        if grid[i][j] != "#":
            continue
        for k in range(j + 1, cols):
            if grid[i][k] != "#":
                continue
            d = k - j
            if i + d < rows and grid[i + d][j] == "#" and grid[i + d][k] == "#":
                result += 1

print(result)