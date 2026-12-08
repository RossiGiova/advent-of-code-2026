import re
from z3 import Real, Solver, sat

with open("day07/test.txt") as file:
    lines = file.read().splitlines()

target = "X"

coords = {}


def pos(name):
    if name not in coords:
        coords[name] = (Real(name + "_x"), Real(name + "_y"))
    return coords[name]


solver = Solver()

for line in lines:
    if m := re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line):
        ax, ay = pos(m.group(1))
        solver.add(ax == int(m.group(2)), ay == int(m.group(3)))
    elif m := re.fullmatch(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
        bx, by = pos(m.group(1))
        ax, ay = pos(m.group(4))
        solver.add(bx == ax + int(m.group(2)), by == ay + int(m.group(3)))
    elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
        cx, cy = pos(m.group(1))
        ax, ay = pos(m.group(2))
        bx, by = pos(m.group(3))
        solver.add(2 * cx == ax + bx, 2 * cy == ay + by)

if solver.check() == sat:
    model = solver.model()
    tx, ty = coords[target]
    x = model[tx]
    y = model[ty]
    print(f"{x},{y}")
