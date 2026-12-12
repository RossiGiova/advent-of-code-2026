import re

PATTERN = re.compile(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?")


def parse(line):
    add, sub, op, limit = PATTERN.fullmatch(line).groups()
    if add is not None:
        kind, value = "+", int(add)
    else:
        kind, value = "-", int(sub)
    return kind, value, op, int(limit) if limit else None


def run(program, acc):
    for kind, value, op, limit in program:
        if op == "<" and not acc < limit:
            continue
        if op == ">" and not acc > limit:
            continue
        acc = acc + value if kind == "+" else value - acc
    return acc


with open("day11/test.txt") as file:
    program = [parse(line) for line in file.read().splitlines() if line]

print(run(program, 2026))


"""
old: version
def check_condition(var1, op, var2):
    if op == ">":
        return int(var1) > int(var2)
    if op == "<":
        return int(var1) < int(var2)

with open("day11/test.txt") as file:
    instructions = [line.replace("\n", "").replace("acc = ", "") for line in file.readlines()]

acc = 2026


for instruction in instructions:
    instruction = instruction.replace("acc", str(acc))
    if "if" in instruction:
        condition = instruction.split("if")[-1].split()
        check = check_condition(condition[0], condition[1], condition[2])
        if check:
            acc = eval(instruction.split("if")[0])
    else:
        acc = eval(instruction)

print(acc)
"""
